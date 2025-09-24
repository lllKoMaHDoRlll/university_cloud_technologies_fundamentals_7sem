import { ref } from 'vue'
import { defineStore } from 'pinia'
import { callApi } from '@/utils';

export const useProductsStore = defineStore('products', () => {
  const products = ref([]);

  const getAll = async (reload = false) => {
    if (!reload && products.value.length) return;
    const res = await callApi('/products');
    products.value = res.data || [];
  };

  const getOne = async (id) => {
    return await callApi(`/products/${id}`);
  };

  const write = async (supplierId, productName, measurementUnit, productPrice) => {
    return await callApi('/products', 'POST', { supplierId, productName, measurementUnit, productPrice });
  };

  const update = async (id, supplierId, productName, measurementUnit, productPrice) => {
    return await callApi(`/products/${id}`, 'POST', { supplierId, productName, measurementUnit, productPrice });
  };

  const remove = async (id) => {
    return await callApi(`/products/${id}`, 'DELETE');
  };

  return {
    products,
    getAll,
    getOne,
    write,
    update,
    remove,
  };
});
