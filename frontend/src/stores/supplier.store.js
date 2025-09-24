import { ref } from 'vue'
import { defineStore } from 'pinia'
import { callApi } from '@/utils';

export const useSuppliersStore = defineStore('suppliers', () => {
  const suppliers = ref([]);

  const getAll = async (reload = false) => {
    if (!reload && suppliers.value.length) return;
    const res = await callApi('/suppliers');
    suppliers.value = res.data || [];
  };

  const getOne = async (id) => {
    return await callApi(`/suppliers/${id}`);
  };

  const write = async (supplierName, supplierAddress, supplierPhone) => {
    return await callApi('/suppliers', 'POST', { supplierName, supplierAddress, supplierPhone });
  };

  const update = async (id, supplierName, supplierAddress, supplierPhone) => {
    return await callApi(`/suppliers/${id}`, 'POST', { supplierName, supplierAddress, supplierPhone });
  };

  const remove = async (id) => {
    return await callApi(`/suppliers/${id}`, 'DELETE');
  };

  return {
    suppliers,
    getAll,
    getOne,
    write,
    update,
    remove,
  };
});
