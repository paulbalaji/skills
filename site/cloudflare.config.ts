import { defineConfig } from "cf/config";

export default defineConfig({
  worker: {
    name: "pbio-skills",
    compatibilityDate: "2026-12-01",
    domains: ["skills.pbio.xyz"],
    workersDev: false,
    previewUrls: false,
    assets: { htmlHandling: "force-trailing-slash", notFoundHandling: "404-page" },
  },
});
