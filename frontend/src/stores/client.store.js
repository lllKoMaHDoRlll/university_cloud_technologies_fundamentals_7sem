import { ref } from 'vue'
import { defineStore } from 'pinia'
import { callApi } from '@/utils';

export const useClientsStore = defineStore('clients', () => {
  const clients = ref([]);

  const getAll = async (reload = false) => {
    if (!reload && clients.value.length) return;
    const res = await callApi('/clients');
    clients.value = res.data || [];
  };

  const getOne = async (id) => {
    return await callApi(`/clients/${id}`);
  };

  const write = async (clientName, clientPhone) => {
    return await callApi('/clients', 'POST', { clientName, clientPhone });
  };

  const update = async (id, clientName, clientPhone) => {
    return await callApi(`/clients/${id}`, 'POST', { clientName, clientPhone });
  };

  const remove = async (id) => {
    return await callApi(`/clients/${id}`, 'DELETE');
  };

  return {
    clients,
    getAll,
    getOne,
    write,
    update,
    remove,
  };
});
