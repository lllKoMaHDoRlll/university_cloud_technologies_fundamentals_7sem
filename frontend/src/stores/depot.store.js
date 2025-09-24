import { ref } from 'vue'
import { defineStore } from 'pinia'
import { callApi } from '@/utils';

export const useDepotsStore = defineStore('depots', () => {
  const depots = ref([]);

  const getAll = async (reload = false) => {
    if (!reload && depots.value.length) return;
    const res = await callApi('/depots');
    depots.value = res.data || [];
  };

  const getOne = async (id) => {
    return await callApi(`/depots/${id}`);
  };

  const write = async (depotAddress) => {
    return await callApi('/depots', 'POST', { depotAddress });
  };

  const update = async (id, depotAddress) => {
    return await callApi(`/depots/${id}`, 'POST', { depotAddress });
  };

  const remove = async (id) => {
    return await callApi(`/depots/${id}`, 'DELETE');
  };

  return {
    depots,
    getAll,
    getOne,
    write,
    update,
    remove,
  };
});
