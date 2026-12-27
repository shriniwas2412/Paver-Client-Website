const fs = require("fs");
const path = require("path");
const ROOT = path.join(__dirname, "..", "..");
// the address the site was built for (github.io or the real domain), read from the home page so a domain change needs no edit here
const SITE_URL = fs.readFileSync(path.join(ROOT, "index.html"), "utf8").match(/<link rel="canonical" href="([^"]+)"/)[1];
/** Every page in sitemap.xml, as a path relative to the site root (e.g. "products/"). */
function sitemapPaths() {
  const xml = fs.readFileSync(path.join(ROOT, "sitemap.xml"), "utf8");
  return [...xml.matchAll(/<loc>([^<]+)<\/loc>/g)].map(m => m[1].replace(SITE_URL, ""));
}
module.exports = { sitemapPaths, SITE_URL };
