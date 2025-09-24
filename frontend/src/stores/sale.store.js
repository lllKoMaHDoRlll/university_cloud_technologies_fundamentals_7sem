import { ref } from 'vue'
import { defineStore } from 'pinia'
import { callApi } from '@/utils';

export const useSalesStore = defineStore('sales', () => {
  const sales = ref([]);

  const getAll = async (reload = false) => {
    if (!reload && sales.value.length) return;
    const res = await callApi('/sales');
    sales.value = res.data || [];
  };

  const getOne = async (id) => {
    return await callApi(`/sales/${id}`);
  };

  const write = async (clientId, saleDate, deliverDate, totalValue) => {
    return await callApi('/sales', 'POST', { clientId, saleDate, deliverDate, totalValue });
  };

  const update = async (id, clientId, saleDate, deliverDate, totalValue) => {
    return await callApi(`/sales/${id}`, 'POST', { clientId, saleDate, deliverDate, totalValue });
  };

  const remove = async (id) => {
    return await callApi(`/sales/${id}`, 'DELETE');
  };

  return {
    sales,
    getAll,
    getOne,
    write,
    update,
    remove,
  };
});
