<script setup>
import { Button, Card, Column, DataTable, Dialog, InputText } from 'primevue';
import { onMounted, ref } from 'vue';
import { FilterMatchMode } from '@primevue/core/api';
import { useDepotsStore } from '@/stores/depot.store';

const depotsStore = useDepotsStore();

const filters = ref({
  id: { value: null, matchMode: FilterMatchMode.STARTS_WITH },
  address: { value: null, matchMode: FilterMatchMode.CONTAINS },
})
const editingRows = ref([]);
const addDialogVisible = ref(false);
const addDialogValue = ref({
  address: '',
});

async function onRowEditSave(event) {
  await depotsStore.update(...Object.values(event.newData));
  depotsStore.depots[event.index] = event.newData;
}

async function onDeleteButtonClick(id) {
  await depotsStore.remove(id);
  depotsStore.depots.splice(depotsStore.depots.findIndex((value) => value.id === id), 1);
}

async function onAddDepotButtonClick() {
  if (addDialogValue.value.address === '') return;
  await depotsStore.write(...Object.values(addDialogValue.value));
  addDialogVisible.value = false;
  depotsStore.getAll(true);
}

onMounted(() => {
  depotsStore.getAll();
});
</script>

<template>
  <Card class="m-2 p-2">
    <template #header>
      <div class="flex justify-content-between mx-3 mt-2 align-items-center">
        <h2>Склады</h2>
        <Button
          icon="pi pi-plus"
          rounded
          @click="addDialogVisible = true"
        ></Button>
      </div>
    </template>
    <template #content>
      <DataTable
        :value="depotsStore.depots"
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
          field="address"
          header="Адрес"
          filter-field="address"
          sortable
        >
          <template #filter="{ filterModel, filterCallback }">
            <InputText v-model="filterModel.value" type="text" @input="filterCallback()" placeholder="Address" />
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
    header="Добавить Склад"
  >
    <div class="flex flex-column items-center gap-2 mb-3">
      <label
        for="adress"
        class="font-semibold w-24"
      >
        Адрес
      </label>
      <InputText
        v-model="addDialogValue.address"
        id="adress"
        class="flex-auto"
        autocomplete="off"
      />
    </div>
    <div class="flex justify-content-between gap-2">
        <Button type="button" label="Отмена" severity="secondary" @click="addDialogVisible = false"></Button>
        <Button type="button" label="Сохранить" @click="onAddDepotButtonClick"></Button>
    </div>
  </Dialog>
</template>
