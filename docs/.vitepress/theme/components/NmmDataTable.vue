<script setup lang="ts">
import { computed, ref, watch } from 'vue'
import csvText from '../../../../data/nmm-chinese-pharmacopoeia-2020.csv?raw'

type Locale = 'en' | 'zh'

type NmmRow = {
  chp_index: string
  chinese_name: string
  latin_name: string
  english_name: string
  source_type: string
}

const props = withDefaults(
  defineProps<{
    sourceType?: string
    locale?: Locale
    pageSize?: number
  }>(),
  {
    locale: 'en',
    pageSize: 25
  }
)

const sourceTypeOrder = ['plant', 'animal', 'mineral', 'fungal', 'algal', 'chemical']

const sourceTypeNames: Record<string, Record<Locale, string>> = {
  plant: { en: 'Plant', zh: '植物药' },
  animal: { en: 'Animal', zh: '动物药' },
  mineral: { en: 'Mineral', zh: '矿物药' },
  fungal: { en: 'Fungal', zh: '真菌药' },
  algal: { en: 'Algal', zh: '藻类药' },
  chemical: { en: 'Chemical', zh: '化学物质' }
}

const copy = {
  en: {
    search: 'Search',
    searchPlaceholder: 'Name, Latin name, English name, or index',
    source: 'Source types',
    pageSize: 'Rows',
    allSources: 'All',
    noResults: 'No matching records.',
    previous: 'Previous',
    next: 'Next',
    columns: {
      chpIndex: 'CHP index',
      chineseName: 'Chinese name',
      latinName: 'Latin name',
      englishName: 'English name',
      sourceType: 'Source type'
    },
    rowsShown: (shown: number, total: number) => `Showing ${shown} of ${total} records`,
    page: (current: number, total: number) => `Page ${current} / ${total}`
  },
  zh: {
    search: '搜索',
    searchPlaceholder: '中文名、拉丁名、英文名或编号',
    source: '来源类型',
    pageSize: '每页',
    allSources: '全部',
    noResults: '没有匹配记录。',
    previous: '上一页',
    next: '下一页',
    columns: {
      chpIndex: '药典序号',
      chineseName: '中文名',
      latinName: '拉丁药名',
      englishName: '英文名',
      sourceType: '来源类型'
    },
    rowsShown: (shown: number, total: number) => `显示 ${shown} / ${total} 条记录`,
    page: (current: number, total: number) => `第 ${current} / ${total} 页`
  }
}

function parseCsv(source: string): Record<string, string>[] {
  const parsedRows: string[][] = []
  let row: string[] = []
  let cell = ''
  let inQuotes = false

  for (let index = 0; index < source.length; index += 1) {
    const char = source[index]
    const nextChar = source[index + 1]

    if (char === '"') {
      if (inQuotes && nextChar === '"') {
        cell += '"'
        index += 1
      } else {
        inQuotes = !inQuotes
      }
      continue
    }

    if (char === ',' && !inQuotes) {
      row.push(cell)
      cell = ''
      continue
    }

    if ((char === '\n' || char === '\r') && !inQuotes) {
      if (char === '\r' && nextChar === '\n') {
        index += 1
      }
      row.push(cell)
      if (row.some((value) => value.length > 0)) {
        parsedRows.push(row)
      }
      row = []
      cell = ''
      continue
    }

    cell += char
  }

  if (cell.length > 0 || row.length > 0) {
    row.push(cell)
    parsedRows.push(row)
  }

  const headers = parsedRows.shift()?.map((header) => header.replace(/^\uFEFF/, '').trim()) ?? []
  return parsedRows.map((values) =>
    Object.fromEntries(headers.map((header, index) => [header, values[index] ?? '']))
  )
}

const rows = parseCsv(csvText) as NmmRow[]
const labels = computed(() => copy[props.locale])
const query = ref('')
const selectedSourceTypes = ref<string[]>(props.sourceType ? [props.sourceType] : [])
const selectedPageSize = ref(props.pageSize)
const currentPage = ref(1)

const sourceTypes = computed(() => {
  const found = new Set(rows.map((row) => row.source_type))
  return sourceTypeOrder.filter((sourceType) => found.has(sourceType))
})

const sourceTypeCounts = computed(() =>
  Object.fromEntries(
    sourceTypes.value.map((sourceType) => [
      sourceType,
      rows.filter((row) => row.source_type === sourceType).length
    ])
  ) as Record<string, number>
)

const allSourcesSelected = computed(() => selectedSourceTypes.value.length === 0)

const filteredRows = computed(() => {
  const normalizedQuery = query.value.trim().toLowerCase()
  return rows.filter((row) => {
    const sourceMatches =
      allSourcesSelected.value || selectedSourceTypes.value.includes(row.source_type)

    if (!sourceMatches) {
      return false
    }

    if (!normalizedQuery) {
      return true
    }

    return Object.values(row).some((value) => value.toLowerCase().includes(normalizedQuery))
  })
})

const totalPages = computed(() => Math.max(1, Math.ceil(filteredRows.value.length / selectedPageSize.value)))

const visibleRows = computed(() => {
  const start = (currentPage.value - 1) * selectedPageSize.value
  return filteredRows.value.slice(start, start + selectedPageSize.value)
})

function displaySourceType(sourceType: string): string {
  return sourceTypeNames[sourceType]?.[props.locale] ?? sourceType
}

function selectAllSources() {
  selectedSourceTypes.value = []
}

function toggleSourceType(sourceType: string) {
  if (props.sourceType) {
    return
  }

  if (allSourcesSelected.value) {
    selectedSourceTypes.value = [sourceType]
    return
  }

  const selected = new Set(selectedSourceTypes.value)
  if (selected.has(sourceType)) {
    selected.delete(sourceType)
  } else {
    selected.add(sourceType)
  }
  selectedSourceTypes.value = Array.from(selected).sort(
    (left, right) => sourceTypeOrder.indexOf(left) - sourceTypeOrder.indexOf(right)
  )
}

function previousPage() {
  currentPage.value = Math.max(1, currentPage.value - 1)
}

function nextPage() {
  currentPage.value = Math.min(totalPages.value, currentPage.value + 1)
}

watch(
  () => props.sourceType,
  (value) => {
    selectedSourceTypes.value = value ? [value] : []
    currentPage.value = 1
  }
)

watch([query, selectedSourceTypes, selectedPageSize], () => {
  currentPage.value = 1
})

watch(totalPages, (pageCount) => {
  if (currentPage.value > pageCount) {
    currentPage.value = pageCount
  }
})
</script>

<template>
  <section class="nmm-table-panel">
    <div class="nmm-table-toolbar">
      <div class="nmm-table-field">
        <label for="nmm-table-search">{{ labels.search }}</label>
        <input
          id="nmm-table-search"
          v-model="query"
          class="nmm-table-input"
          type="search"
          :placeholder="labels.searchPlaceholder"
        >
      </div>

      <div class="nmm-table-field nmm-table-source-filter">
        <label for="nmm-table-source">{{ labels.source }}</label>
        <div id="nmm-table-source" class="nmm-source-options" role="group" :aria-label="labels.source">
          <button
            class="nmm-source-option"
            :class="{ 'is-active': allSourcesSelected }"
            type="button"
            :aria-pressed="allSourcesSelected"
            :disabled="Boolean(sourceType)"
            @click="selectAllSources"
          >
            {{ labels.allSources }}
            <span>{{ rows.length }}</span>
          </button>
          <button
            v-for="source in sourceTypes"
            :key="source"
            class="nmm-source-option"
            :class="{ 'is-active': !allSourcesSelected && selectedSourceTypes.includes(source) }"
            type="button"
            :aria-pressed="!allSourcesSelected && selectedSourceTypes.includes(source)"
            :disabled="Boolean(sourceType)"
            @click="toggleSourceType(source)"
          >
            {{ displaySourceType(source) }}
            <span>{{ sourceTypeCounts[source] }}</span>
          </button>
        </div>
      </div>

      <div class="nmm-table-field">
        <label for="nmm-table-page-size">{{ labels.pageSize }}</label>
        <select id="nmm-table-page-size" v-model.number="selectedPageSize" class="nmm-table-select">
          <option :value="25">25</option>
          <option :value="50">50</option>
          <option :value="100">100</option>
        </select>
      </div>
    </div>

    <div class="nmm-table-status">
      {{ labels.rowsShown(filteredRows.length, rows.length) }}
    </div>

    <div class="nmm-table-scroll">
      <table v-if="visibleRows.length" class="nmm-table">
        <thead>
          <tr>
            <th class="nmm-table-number">{{ labels.columns.chpIndex }}</th>
            <th>{{ labels.columns.chineseName }}</th>
            <th>{{ labels.columns.latinName }}</th>
            <th>{{ labels.columns.englishName }}</th>
            <th class="nmm-table-source">{{ labels.columns.sourceType }}</th>
          </tr>
        </thead>
        <tbody>
          <tr v-for="row in visibleRows" :key="row.chp_index">
            <td class="nmm-table-number">{{ row.chp_index }}</td>
            <td>{{ row.chinese_name }}</td>
            <td><em>{{ row.latin_name }}</em></td>
            <td>{{ row.english_name }}</td>
            <td class="nmm-table-source">{{ displaySourceType(row.source_type) }}</td>
          </tr>
        </tbody>
      </table>
      <div v-else class="nmm-table-empty">{{ labels.noResults }}</div>
    </div>

    <div class="nmm-table-pager">
      <button class="nmm-table-button" type="button" :disabled="currentPage === 1" @click="previousPage">
        {{ labels.previous }}
      </button>
      <span>{{ labels.page(currentPage, totalPages) }}</span>
      <button class="nmm-table-button" type="button" :disabled="currentPage === totalPages" @click="nextPage">
        {{ labels.next }}
      </button>
    </div>
  </section>
</template>
