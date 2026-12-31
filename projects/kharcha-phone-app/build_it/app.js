// Turns the page into an app: right size on a phone, name and icon, and it opens without internet. Ready for you, no need to type it.
const add_ = (tag, more) => document.head.append(Object.assign(document.createElement(tag), more));
if (!document.querySelector("meta[name=viewport]")) add_("meta", { name: "viewport", content: "width=device-width, initial-scale=1" });
if (!document.title) document.title = "Kharcha";
add_("link", { rel: "manifest", href: "manifest.json" });
add_("link", { rel: "icon", href: "icon.png" });
add_("link", { rel: "apple-touch-icon", href: "icon.png" });
add_("meta", { name: "theme-color", content: "#0f1115" });
if ("serviceWorker" in navigator) navigator.serviceWorker.register("sw.js");
if (navigator.storage && navigator.storage.persist) navigator.storage.persist();
