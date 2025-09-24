import { ref } from 'vue'
import { defineStore } from 'pinia'
import { callApi } from '@/utils';

export const useSupplyItemsStore = defineStore('supply_items', () => {
  const supplyItems = ref([]);

  const getAll = async (reload = false) => {
    if (!reload && supplyItems.value.length) return;
    const res = await callApi('/supply-items');
    supplyItems.value = res.data || [];
  };

  const getOne = async (id) => {
    return await callApi(`/supply-items/${id}`);
  };

  const write = async (supplyId, productId, quantity) => {
    return await callApi('/supply-items', 'POST', { supplyId, productId, quantity });
  };

  const update = async (id, supplyId, productId, quantity) => {
    return await callApi(`/supply-items/${id}`, 'POST', { supplyId, productId, quantity });
  };

  const remove = async (id) => {
    return await callApi(`/supply-items/${id}`, 'DELETE');
  };

  return {
    supplyItems,
    getAll,
    getOne,
    write,
    update,
    remove,
  };
});
