<script setup>
import { useClientsStore } from '@/stores/client.store';
import { Button, Card, Column, DataTable, InputText } from 'primevue';
import { onMounted, ref } from 'vue';
import { FilterMatchMode } from '@primevue/core/api';

const clientsStore = useClientsStore();

const filters = ref({
  id: { value: null, matchMode: FilterMatchMode.STARTS_WITH },
  name: { value: null, matchMode: FilterMatchMode.CONTAINS },
  phone: { value: null, matchMode: FilterMatchMode.CONTAINS },
})
const editingRows = ref([]);

async function onRowEditSave(event) {
  await clientsStore.update(...Object.values(event.newData));
  clientsStore.clients[event.index] = event.newData;
}

async function onDeleteButtonClick(id) {
  await clientsStore.remove(id);
  clientsStore.clients.splice(clientsStore.clients.findIndex((value) => value.id === id), 1);
}

onMounted(() => {
  clientsStore.getAll();
});
</script>
<template>
  <Card class="m-2 p-2">
    <template #header>
      <h2 class="ml-2 mt-2">Клиенты</h2>
    </template>
    <template #content>
      <DataTable
        :value="clientsStore.clients"
        edit-mode="row"
        v-model:editing-rows="editingRows"
        dataKey="id"
        @row-edit-save="onRowEditSave"
        v-model:filters="filters"
        filter-display="menu"
        show-gridlines
        striped-rows
        paginator
        :rows="20"
        :rows-per-page-options="[10, 20, 50]"
        sort-field="id"
        :sort-order="1"
        removable-sort
      >
        <Column
          field="id"
          header="Номер"
          filter-field="id"
          sortable
        >
          <template #filter="{ filterModel, filterCallback }">
            <InputText v-model="filterModel.value" type="text" @input="filterCallback()" placeholder="ID" />
          </template>
        </Column>
        <Column
          field="name"
          header="Имя"
          filter-field="name"
          sortable
        >
          <template #filter="{ filterModel, filterCallback }">
            <InputText v-model="filterModel.value" type="text" @input="filterCallback()" placeholder="Name" />
          </template>
          <template #editor="{ data, field }">
            <InputText v-model="data[field]" fluid />
          </template>
        </Column>
        <Column
          field="phone"
          header="Телефон"
          filter-field="phone"
          sortable
        >
          <template #filter="{ filterModel, filterCallback }">
            <InputText v-model="filterModel.value" type="text" @input="filterCallback()" placeholder="Phone" />
          </template>
          <template #editor="{ data, field }">
            <InputText v-model="data[field]" fluid />
          </template>
        </Column>
        <Column
          :rowEditor="true"
          style="width: 10%;
          min-width: 8rem"
          bodyStyle="text-align:center"
        ></Column>
        <Column
          style="width: 5%;
          min-width: 6rem"
          bodyStyle="text-align:center"
        >
          <template #body="{ data }">
            <Button
              icon="pi pi-trash"
              size="small"
              rounded
              @click="onDeleteButtonClick(data.id)"
            ></Button>
          </template>
        </Column>
      </DataTable>
    </template>
  </Card>
</template>
