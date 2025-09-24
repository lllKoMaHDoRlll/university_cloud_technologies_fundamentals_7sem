import { ref } from 'vue'
import { defineStore } from 'pinia'
import { callApi } from '@/utils';

export const useSaleItemsStore = defineStore('sale_item', () => {
  const saleItems = ref([]);

  const getAll = async (reload = false) => {
    if (!reload && saleItems.value.length) return;
    const res = await callApi('/sale-items');
    saleItems.value = res.data || [];
  };

  const getOne = async (id) => {
    return await callApi(`/sale-items/${id}`);
  };

  const write = async (saleId, depotId, productId, quantity) => {
    return await callApi('/sale-items', 'POST', { saleId, depotId, productId, quantity });
  };

  const update = async (id, saleId, depotId, productId, quantity) => {
    return await callApi(`/sale-items/${id}`, 'POST', { saleId, depotId, productId, quantity });
  };

  const remove = async (id) => {
    return await callApi(`/sale-items/${id}`, 'DELETE');
  };

  return {
    saleItems,
    getAll,
    getOne,
    write,
    update,
    remove,
  };
});
