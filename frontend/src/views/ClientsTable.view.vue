<script setup>
import { useClientsStore } from '@/stores/client.store';
import { Button, Card, Column, DataTable, Dialog, InputText } from 'primevue';
import { onMounted, ref } from 'vue';
import { FilterMatchMode } from '@primevue/core/api';

const clientsStore = useClientsStore();

const filters = ref({
  id: { value: null, matchMode: FilterMatchMode.STARTS_WITH },
  name: { value: null, matchMode: FilterMatchMode.CONTAINS },
  phone: { value: null, matchMode: FilterMatchMode.CONTAINS },
})
const editingRows = ref([]);
const addDialogVisible = ref(false);
const addDialogValue = ref({
  name: '',
  phone: '',
});

async function onRowEditSave(event) {
  await clientsStore.update(...Object.values(event.newData));
  clientsStore.clients[event.index] = event.newData;
}

async function onDeleteButtonClick(id) {
  await clientsStore.remove(id);
  clientsStore.clients.splice(clientsStore.clients.findIndex((value) => value.id === id), 1);
}

async function onAddClientButtonClick() {
  if (addDialogValue.value.name === '' || addDialogValue.value.phone === '') return;
  await clientsStore.write(...Object.values(addDialogValue.value));
  addDialogVisible.value = false;
  clientsStore.getAll(true);
}

onMounted(() => {
  clientsStore.getAll();
});
</script>
<template>
  <Card class="m-2 p-2">
    <template #header>
      <div class="flex justify-content-between mx-3 mt-2 align-items-center">
        <h2>Клиенты</h2>
        <Button
          icon="pi pi-plus"
          rounded
          @click="addDialogVisible = true"
        ></Button>
      </div>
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
  <Dialog
    v-model:visible="addDialogVisible"
    modal
    header="Добавить Клиента"
  >
    <div class="flex flex-column items-center gap-2 mb-3">
      <label
        for="name"
        class="font-semibold w-24"
      >
        Имя
      </label>
      <InputText
        v-model="addDialogValue.name"
        id="name"
        class="flex-auto"
        autocomplete="off"
      />
    </div>
    <div class="flex flex-column items-center gap-2 mb-3">
      <label
        for="phone"
        class="font-semibold w-24"
      >
        Телефон
      </label>
      <InputText
        v-model="addDialogValue.phone"
        id="phone"
        class="flex-auto"
        autocomplete="off"
      />
    </div>
    <div class="flex justify-content-between gap-2">
        <Button type="button" label="Отмена" severity="secondary" @click="addDialogVisible = false"></Button>
        <Button type="button" label="Сохранить" @click="onAddClientButtonClick"></Button>
    </div>
  </Dialog>
</template>
