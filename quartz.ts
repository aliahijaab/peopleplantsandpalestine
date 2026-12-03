import { loadQuartzConfig, loadQuartzLayout } from "./quartz/plugins/loader/config-loader"
import * as ExternalPlugin from "./.quartz/plugins"

ExternalPlugin.Explorer({
  filterFn: (node) => {
    const omit = new Set([
      "resources",
      "images",
      "tags",
    ])

    return !omit.has(node.displayName.toLowerCase())
  },

  sortFn: (a, b) => {
    const getRank = (name: string) => {
      switch (name.toLowerCase()) {
        case "about this garden":
          return 1
        case "browse by subject":
          return 2
        default:
          return 0
      }
    }

    const rankA = getRank(a.displayName)
    const rankB = getRank(b.displayName)

    if (rankA !== rankB) {
      return rankA - rankB
    }

    return a.displayName.localeCompare(b.displayName)
  },

  order: ["filter", "map", "sort"],
})

const config = await loadQuartzConfig()
export default config
export const layout = await loadQuartzLayout()
