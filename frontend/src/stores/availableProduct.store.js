import { ref } from 'vue'
import { defineStore } from 'pinia'
import { callApi } from '@/utils';

export const useAvailableProductsStore = defineStore('available_products', () => {
  const availableProducts = ref([]);

  const getAll = async (reload = false) => {
    if (!reload && availableProducts.value.length) return;
    const res = await callApi('/available-products');
    availableProducts.value = res.data || [];
  };

  const getOne = async (id) => {
    return await callApi(`/available-products/${id}`);
  };

  const write = async (depotId, productId, quantity) => {
    return await callApi('/available-products', 'POST', { depotId, productId, quantity });
  };

  const update = async (id, depotId, productId, quantity) => {
    return await callApi(`/available-products/${id}`, 'POST', { depotId, productId, quantity });
  };

  const remove = async (id) => {
    return await callApi(`/available-products/${id}`, 'DELETE');
  };

  return {
    availableProducts,
    getAll,
    getOne,
    write,
    update,
    remove,
  };
});
