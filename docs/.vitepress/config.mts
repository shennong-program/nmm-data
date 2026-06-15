import { defineConfig } from 'vitepress'

const enSidebar = [
  {
    text: 'Guide',
    items: [
      { text: 'Overview', link: '/en/' },
      { text: 'Catalogue Notes', link: '/en/data/' },
      { text: 'Materia Medica Catalogue', link: '/en/data/table' }
    ]
  }
]

const zhSidebar = [
  {
    text: '指南',
    items: [
      { text: '概览', link: '/zh/' },
      { text: '名录说明', link: '/zh/data/' },
      { text: '药材名录', link: '/zh/data/table' }
    ]
  }
]

export default defineConfig({
  title: 'Natural Materia Medica Catalogue',
  description: 'A structured open catalogue for natural materia medica.',
  lang: 'en-US',
  base: process.env.VITEPRESS_BASE ?? '/',
  cleanUrls: true,
  lastUpdated: true,
  search: {
    provider: 'local'
  },
  themeConfig: {
    nav: [
      { text: 'English', link: '/en/' },
      { text: '中文', link: '/zh/' }
    ],
    socialLinks: [
      { icon: 'github', link: 'https://github.com/shennong-program/nmm-data' }
    ]
  },
  locales: {
    en: {
      label: 'English',
      lang: 'en-US',
      title: 'Natural Materia Medica Catalogue',
      description: 'A structured open catalogue for natural materia medica.',
      themeConfig: {
        nav: [
          { text: 'Guide', link: '/en/' },
          { text: 'Catalogue', link: '/en/data/table' }
        ],
        sidebar: {
          '/en/': enSidebar
        },
        editLink: {
          pattern: 'https://github.com/shennong-program/nmm-data/edit/main/docs/:path',
          text: 'Edit this page'
        },
        docFooter: {
          prev: 'Previous page',
          next: 'Next page'
        },
        outline: {
          label: 'On this page'
        }
      }
    },
    zh: {
      label: '简体中文',
      lang: 'zh-CN',
      title: '天然药材名录',
      description: '中药天然药材结构化开放名录。',
      themeConfig: {
        nav: [
          { text: '指南', link: '/zh/' },
          { text: '药材名录', link: '/zh/data/table' }
        ],
        sidebar: {
          '/zh/': zhSidebar
        },
        editLink: {
          pattern: 'https://github.com/shennong-program/nmm-data/edit/main/docs/:path',
          text: '编辑本页'
        },
        docFooter: {
          prev: '上一页',
          next: '下一页'
        },
        outline: {
          label: '页面导航'
        },
        lastUpdated: {
          text: '最后更新'
        }
      }
    }
  }
})
