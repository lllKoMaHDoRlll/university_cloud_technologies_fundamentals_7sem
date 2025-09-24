import { ref } from 'vue'
import { defineStore } from 'pinia'
import { callApi } from '@/utils';

export const useSuppliesStore = defineStore('supplies', () => {
  const supplies = ref([]);

  const getAll = async (reload = false) => {
    if (!reload && supplies.value.length) return;
    const res = await callApi('/supplies');
    supplies.value = res.data || [];
  };

  const getOne = async (id) => {
    return await callApi(`/supplies/${id}`);
  };

  const write = async (supplierId, depotId, supplyDate) => {
    return await callApi('/supplies', 'POST', { supplierId, depotId, supplyDate });
  };

  const update = async (id, supplierId, depotId, supplyDate) => {
    return await callApi(`/supplies/${id}`, 'POST', { supplierId, depotId, supplyDate });
  };

  const remove = async (id) => {
    return await callApi(`/supplies/${id}`, 'DELETE');
  };

  return {
    supplies,
    getAll,
    getOne,
    write,
    update,
    remove,
  };
});
