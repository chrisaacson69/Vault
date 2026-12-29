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

  // Page header (layouts/page.njk): the page's own `# ` heading is the title, so the layout must not print a second one.
  eleventyConfig.addFilter("splitHeading", (html) => {
    const m = /^\s*(<h1[^>]*>[\s\S]*?<\/h1>)([\s\S]*)$/.exec(html || "");
    return m ? { heading: m[1], rest: m[2] } : { heading: "", rest: html };
  });
  // `created: 2026-12-29` arrives as a UTC Date; partial dates ("2026-02", "2026") arrive as written.
  eleventyConfig.addFilter("pageDate", (d) => d instanceof Date
    ? d.toLocaleDateString("en-US", { timeZone: "UTC", year: "numeric", month: "long", day: "numeric" }) : d);
  // True when the page already opens with its summary as a quote.
  const plain = (html) => String(html).replace(/<[^>]+>/g, "").replace(/&[a-z#0-9]+;/gi, " ").replace(/[^\p{L}\p{N}]+/gu, " ").trim().toLowerCase();
  eleventyConfig.addFilter("opensWith", (html, summary) => {
    const quote = /<blockquote>([\s\S]*?)<\/blockquote>/.exec(html || "");
    return !!quote && plain(quote[1]) === plain(summary);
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
