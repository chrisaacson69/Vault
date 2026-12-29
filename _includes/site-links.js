// Resolves links in rendered pages so the public site never emits a dead internal link.
// Decided at build time from what exists, so nobody maintains links by hand:
//   1. target is a page on the site     -> its real site URL (honours a custom permalink)
//   2. target exists but isn't a page  -> the file on GitHub
//   3. target isn't in the checkout    -> plain text (e.g. transcripts kept offline)
const fs = require("fs");
const path = require("path");

const REPO = "https://github.com/chrisaacson69/Vault";
const BRANCH = "master";
const SKIP_DIRS = ["node_modules", "_site", "_includes", "raw", "logs", "tasks", "career"];
// Agent instructions, scaffolding and the GitHub front page: files, but not pages.
const NOT_PAGES = /(^|\/)(CLAUDE|_template)\.md$|^README\.md$|^2026-04-07\.md$/;

// THE publish rule, used by both the build and the link resolver:
// every markdown file is a page unless its front matter says `published: false`.
const isPage = (src, published) => !NOT_PAGES.test(src) && String(published).toLowerCase() !== "false";
const cleanPath = (p) => p.replace(/\\/g, "/").replace(/^\.\//, "");

const frontMatter = (text) => (/^\uFEFF?---\r?\n([\s\S]*?)\r?\n---/.exec(text) || [])[1] || "";

// Where a page lives unless it sets a permalink: README.md is its folder's page.
const defaultUrl = (src) => "/" + src.replace(/(^|\/)README\.md$/i, "$1").replace(/\.md$/i, "/");

function sitePages(root) {
  const pages = new Map(); // source path -> site URL
  (function walk(dir) {
    for (const e of fs.readdirSync(path.join(root, dir), { withFileTypes: true })) {
      if (e.name.startsWith(".") || SKIP_DIRS.includes(e.name)) continue;
      const rel = dir ? `${dir}/${e.name}` : e.name;
      if (e.isDirectory()) walk(rel);
      else if (e.name.endsWith(".md")) {
        const fm = frontMatter(fs.readFileSync(path.join(root, rel), "utf8"));
        const published = /^published:\s*["']?(\w+)/m.exec(fm);
        if (!isPage(rel, published && published[1])) continue;
        const permalink = /^permalink:\s*["']?([^"'\r\n]+?)["']?\s*$/m.exec(fm);
        pages.set(rel, permalink ? permalink[1] : defaultUrl(rel));
      }
    }
  })("");
  return pages;
}

// Gives each heading the id GitHub would, so one `page.md#section` link works in both places.
const ENTITIES = { amp: "&", lt: "<", gt: ">", quot: '"', "#39": "'" };
const slug = (html) => html.replace(/<[^>]*>/g, "").replace(/&(amp|lt|gt|quot|#39);/g, (m, e) => ENTITIES[e])
  .trim().toLowerCase().replace(/[^\p{L}\p{M}\p{N}\p{Pc}\- ]/gu, "").replace(/ /g, "-");

function addHeadingIds(html) {
  const used = new Map([...html.matchAll(/<[a-z][^>]*?\sid="([^"]+)"/gi)].map((m) => [m[1], 0]));
  return html.replace(/<(h[1-6])>([\s\S]*?)<\/\1>/g, (m, tag, inner) => {
    const base = slug(inner);
    let id = base;
    while (used.has(id)) {
      used.set(base, used.get(base) + 1);
      id = `${base}-${used.get(base)}`;
    }
    if (!id) return m;
    used.set(id, 0);
    return `<${tag} id="${id}">${inner}</${tag}>`;
  });
}

function makeResolver(root, prefix) {
  const pages = sitePages(root);
  const urls = new Set([...pages.values(), "/"]);
  const encode = (p) => p.split("/").map(encodeURIComponent).join("/");

  // Returns a URL, or null when there is nothing public to link to.
  function resolve(srcDir, target) {
    let rel;
    try {
      rel = decodeURIComponent(target);
    } catch {
      rel = target;
    }
    rel = path.posix.normalize(path.posix.join(srcDir, rel)).replace(/\/+$/, "");
    if (rel === "." || rel === "") return `${prefix}/`;
    if (rel.startsWith("..")) return null;
    const page = pages.get(rel) || pages.get(`${rel}/README.md`);
    if (page) return prefix + page;
    const abs = path.join(root, rel);
    if (!fs.existsSync(abs)) return null;
    return `${REPO}/${fs.statSync(abs).isDirectory() ? "tree" : "blob"}/${BRANCH}/${encode(rel)}`;
  }

  // "Back" goes to the nearest ancestor that is a page. The tag list lives at /tags/_index/.
  function back(pageUrl) {
    let u = pageUrl;
    while (u !== "/") {
      u = u.replace(/[^/]+\/?$/, "");
      if (urls.has(u)) break;
      if (u !== pageUrl && urls.has(`${u}_index/`) && `${u}_index/` !== pageUrl) return `${prefix}${u}_index/`;
    }
    return prefix + u;
  }

  return function rewrite(html, inputPath, pageUrl) {
    const src = cleanPath(inputPath);
    const srcDir = path.posix.dirname(src);
    html = html.replace(/(class="back-link"><a href=")[^"]*(")/, (m, a, b) => a + back(pageUrl) + b);
    return html.replace(/<a\b([^>]*?)\shref="([^"#]+)(#[^"]*)?"([^>]*)>([\s\S]*?)<\/a>/g,
      (m, pre, href, hash, post, inner) => {
        if (/^([a-z][a-z0-9+.-]*:|\/)/i.test(href)) return m; // external or already absolute
        const url = resolve(srcDir, href.replace(/&amp;/g, "&"));
        return url ? `<a${pre} href="${url}${hash || ""}"${post}>${inner}</a>` : inner;
      });
  };
}

module.exports = { makeResolver, addHeadingIds, isPage, cleanPath, defaultUrl, SKIP_DIRS };
