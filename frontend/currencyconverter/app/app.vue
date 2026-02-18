<template>
  <div class="min-h-screen flex items-center justify-center bg-gray-50">
    <div class="bg-white shadow-lg rounded-2xl p-8 w-full max-w-md transition-all">
      <h1 class="text-2xl font-bold mb-6 text-center text-gray-800">Currency Converter</h1>
      <form @submit.prevent="convert" class="space-y-4">
        <div>
          <label class="block text-gray-600 mb-1" for="amount">Amount</label>
          <input v-model.number="amount" id="amount" type="number" min="0" step="any" required class="w-full px-4 py-2 border border-gray-200 rounded-lg focus:outline-none focus:ring-2 focus:ring-blue-400 transition" placeholder="Enter amount" />
        </div>
        <div class="flex space-x-2">
          <div class="flex-1">
            <label class="block text-gray-600 mb-1" for="from">From</label>
            <select v-model="from" id="from" class="w-full px-4 py-2 border border-gray-200 rounded-lg focus:outline-none focus:ring-2 focus:ring-blue-400 transition">
              <option v-for="c in currencies" :key="c" :value="c">{{ c }}</option>
            </select>
          </div>
          <div class="flex-1">
            <label class="block text-gray-600 mb-1" for="to">To</label>
            <select v-model="to" id="to" class="w-full px-4 py-2 border border-gray-200 rounded-lg focus:outline-none focus:ring-2 focus:ring-blue-400 transition">
              <option v-for="c in currencies" :key="c" :value="c">{{ c }}</option>
            </select>
          </div>
        </div>
        <button type="submit" class="w-full py-2 mt-2 bg-blue-500 hover:bg-blue-600 text-white font-semibold rounded-lg shadow transition">Convert</button>
      </form>
      <div v-if="result !== null" class="mt-6 text-center">
        <span class="text-lg text-gray-700">Result: </span>
        <span class="text-xl font-bold text-blue-600">{{ result }}</span>
      </div>
      <div v-if="error" class="mt-4 text-center text-red-500">{{ error }}</div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref } from 'vue'

const amount = ref(1)
const from = ref('USD')
const to = ref('EUR')
const result = ref<null | string>(null)
const error = ref('')
const currencies = [
  'USD', 'EUR', 'GBP', 'JPY', 'CNY', 'RUB', 'INR', 'BRL', 'CAD', 'AUD'
]

async function convert() {
  error.value = ''
  result.value = null
  try {
    const res = await fetch('http://localhost:8000/convert?from_currency=' + from.value + '&to_currency=' + to.value + '&amount=' + amount.value, {
      method: 'GET',
      headers: { 'Content-Type': 'application/json' }
    })
    if (!res.ok) throw new Error('Conversion failed')
    const data = await res.json()
    if (data.error) throw new Error(data.error)
    result.value = data.formatted
  } catch (e: any) {
    error.value = e.message || 'Error occurred'
  }
}
</script>

<!-- Tailwind CSS is used for styling -->
