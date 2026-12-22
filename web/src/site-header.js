// SPDX-License-Identifier: MIT
import { initCitationCopy } from "./site-footer.js";

initCitationCopy();

// Shared English navigation for the explorer and secondary pages, including file:// use.
(() => {
  "use strict";
  const page = document.body.dataset.page;
  const isApp = page === "app";
  const isHelp = page === "help";
  const isTutorial = page === "tutorials";
  const isProject = page === "project";
  const siteRoot = isProject ? "../" : "";
  const projectPath =
    document.location?.protocol === "file:" ? "project/index.html" : "project/";
  const brandLink = isApp
    ? "#"
    : siteRoot + "index.html#view=" + (isProject ? "kymographs" : "library");
  const tutorialLink = document.body.dataset.tutorials
    ? `<a class="nav ${isTutorial ? "active" : ""}" href="${siteRoot}tutorials.html" ${isTutorial ? 'aria-current="page"' : ""}>Tutorials</a>`
    : "";
  const navItem = (section, label) =>
    isApp
      ? `<button id="${section}Nav" class="nav">${label}</button>`
      : `<a class="nav" href="${siteRoot}index.html#view=${section}">${label}</a>`;
  const mount = document.querySelector("#siteHeader");
  mount.outerHTML = `<header class="topbar">
  <a class="brand" href="${brandLink}" aria-label="${isProject ? "Return to the atlas" : "Return to the library"}"><span class="logo" aria-hidden="true"><img src="${siteRoot}brand/icon.svg?v=clock" alt="" width="28" height="28"></span>Clock Explorer</a>
  <nav aria-label="Main navigation">${navItem("kymographs", "Kymographs")}${navItem("library", "Library")}${tutorialLink}<a class="nav ${isProject ? "active" : ""}" href="${siteRoot}${projectPath}" ${isProject ? 'aria-current="page"' : ""}>Project &amp; Paper</a><a id="helpLink" class="nav ${isHelp ? "active" : ""}" href="${siteRoot}help.en.html" ${isHelp ? 'aria-current="page"' : isApp ? 'target="_blank" rel="noopener"' : ""}>Help${isApp ? " ↗" : ""}</a></nav>
 </header>`;
})();
