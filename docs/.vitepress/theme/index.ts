import DefaultTheme from 'vitepress/theme'
import type { Theme } from 'vitepress'
import NmmDataTable from './components/NmmDataTable.vue'
import './custom.css'

export default {
  extends: DefaultTheme,
  enhanceApp({ app }) {
    app.component('NmmDataTable', NmmDataTable)
  }
} satisfies Theme
