const fs = require("fs");
const { makeResolver, addHeadingIds, isPage, cleanPath, defaultUrl, SKIP_DIRS } = require("./_includes/site-links.js");

module.exports = function(eleventyConfig) {

  // Headings get ids so section links land. Links in rendered markdown: site page if there is one, else GitHub, else plain text.
  const prefix = (process.env.PATH_PREFIX || "/").replace(/\/+$/, ""); // "" or "/Vault"
  const rewriteLinks = makeResolver(__dirname, prefix);
  eleventyConfig.addTransform("resolveMdLinks", function(content) {
    if (!(this.page.outputPath || "").endsWith(".html")) return content;
    if (!/\.md$/i.test(this.page.inputPath || "")) return content;
    return rewriteLinks(addHeadingIds(content), this.page.inputPath, this.page.url);
  });

  // Defaults, so a page needs no site-specific front matter. index.html opts out of the layout.
  eleventyConfig.addGlobalData("layout", "layouts/page.njk");
  eleventyConfig.addGlobalData("eleventyComputed", {
    // A README is its folder's page. Eleventy would put it at /folder/README/.
    permalink: (data) => {
      const src = cleanPath(data.page.inputPath || "");
      return data.permalink || (/\/README\.md$/i.test(src) ? defaultUrl(src) : undefined);
    },
    title: (data) => {
      if (data.title || !/\.md$/i.test(data.page.inputPath || "")) return data.title;
      const heading = /^# (.+)$/m.exec(fs.readFileSync(data.page.inputPath, "utf8"));
      return heading ? heading[1].replace(/[*`]/g, "").trim() : data.page.fileSlug;
    }
  });

  // Pass through static assets
  eleventyConfig.addPassthroughCopy("research/economics/*.html");

  // Folders that never build
  for (const dir of [...SKIP_DIRS, ".claude", ".git"]) eleventyConfig.ignores.add(`${dir}/**`);

  // Every markdown file is a page unless it says `published: false` (rule: isPage in site-links.js)
  eleventyConfig.addPreprocessor("unpublished", "md", (data) => {
    if (!isPage(cleanPath(data.page.inputPath), data.published)) return false;
  });

  return {
    dir: {
      input: ".",
      output: "_site",
      includes: "_includes",
      data: "_data"
    },
    // Markdown bodies are NOT run through Nunjucks: Obsidian/Dataview syntax
    // ({{ }} / {% %}, literal braces, code examples) renders literally instead
    // of breaking the build. Layouts (njk) and the resolveMdLinks transform are
    // unaffected. (Was "njk" — see the per-file templateEngineOverride hack we
    // could then drop.)
    markdownTemplateEngine: false,
    htmlTemplateEngine: "njk",
    templateFormats: ["md", "njk", "html"],
    // Root locally; /Vault/ on GitHub Pages (set via PATH_PREFIX env var in the deploy workflow).
    // Templates must use the `| url` filter on links for this to take effect.
    pathPrefix: process.env.PATH_PREFIX || "/"
  };
};
