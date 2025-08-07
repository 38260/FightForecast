<template>
  <div class="container" style="padding: 20px">
    <!-- 搜索框 -->
    <div style="display: flex; align-items: center; margin-bottom: 20px;">
      <el-input v-model="searchQuery" placeholder="请输入关键字进行搜索" style="width: 300px;"></el-input>
      <el-button @click="filteredTableData" class="centered-button" style="margin-left: 10px;">搜索</el-button>
      <el-button @click="openAddDialog" class="centered-button" style="margin-left: 10px;">增加用户</el-button>
    </div>

    <!-- 表格 -->
    <el-table :data="currentTableData" border style="width: 100%">
      <el-table-column fixed prop="userId" label="用户名" width="250">
        <template #default="scope">
          <el-input v-if="scope.row.editing" v-model="scope.row.userId"></el-input>
          <span v-else>{{ scope.row.userId }}</span>
        </template>
      </el-table-column>

      <el-table-column prop="email" label="邮箱" width="450">
        <template #default="scope">
          <el-input v-if="scope.row.editing" v-model="scope.row.email"></el-input>
          <span v-else>{{ scope.row.email }}</span>
        </template>
      </el-table-column>

      <el-table-column fixed="right" label="操作" width="200">
        <template #default="scope">
          <el-button v-if="scope.row.editing" @click="saveRow(scope.row)" type="text" size="small">保存</el-button>
          <el-button v-if="scope.row.editing" @click="cancelEdit(scope.row)" type="text" size="small">取消</el-button>
          <el-button v-else @click="editRow(scope.row)" type="text" size="small">编辑</el-button>
          <el-button @click="deleteRow(scope.row)" type="text" size="small">删除</el-button>
        </template>
      </el-table-column>
    </el-table>

    <!-- 增加用户的对话框 -->
    <el-dialog v-model="addDialogVisible" title="增加用户">
      <el-form :model="newUser">
        <el-form-item label="用户名">
          <el-input v-model="newUser.userId"></el-input>
        </el-form-item>
        <el-form-item label="邮箱">
          <el-input v-model="newUser.email"></el-input>
        </el-form-item>
      </el-form>
      <span slot="footer" class="dialog-footer">
        <el-button @click="addDialogVisible = false">取消</el-button>
        <el-button type="primary" @click="addFlight">确定</el-button>
      </span>
    </el-dialog>

    <!-- 分页器 -->
    <el-pagination
        background
        layout="prev, pager, next"
        :total="filteredData.length"
        :page-size="pageSize"
        :current-page="currentPage"
        @current-change="handlePageChange"
        style="margin-top: 20px; text-align: center;">
    </el-pagination>
  </div>
</template>

<script>
import { ref, onMounted } from 'vue';
import axios from 'axios';
import {
  ElMessage,
  ElButton,
  ElDialog,
  ElInput,
  ElForm,
  ElFormItem,
  ElTable,
  ElTableColumn,
  ElMessageBox,
  ElPagination
} from 'element-plus';

export default {
  components: {
    ElButton,
    ElDialog,
    ElInput,
    ElForm,
    ElFormItem,
    ElTable,
    ElTableColumn,
    ElPagination
  },

  setup() {
    const searchQuery = ref('');
    const tableData = ref([]);
    const filteredData = ref([]);
    const currentTableData = ref([]);
    const addDialogVisible = ref(false);
    const newUser = ref({
      userId: '',
      email: '',
    });

    const currentPage = ref(1);
    const pageSize = ref(10);

    const fetchUserData = async () => {
      try {
        const response = await axios.get('http://localhost:8000/adminUsers/data');
        tableData.value = response.data.data;
        filteredData.value = response.data.data.slice();
        filteredData.value.forEach(item => {
          item.editing = false;
        });
        updateCurrentTableData();
      } catch (error) {
        console.error('获取用户数据失败:', error);
      }
    };

    const openAddDialog = () => {
      addDialogVisible.value = true;
    };

    const addFlight = () => {
      console.log(newUser.value);
      axios.post('http://localhost:8000/adminUsers/add', newUser.value)
          .then(() => {
            ElMessage.success('增加成功!');
            addDialogVisible.value = false;
            fetchUserData();
            newUser.value = {
              userId:"",
              email:"",
            };
          })
          .catch(error => {
            console.error('增加失败:', error);
            ElMessage.error('增加失败!用户已存在！');
          });
    };

    const editRow = (row) => {
      cancelAllEdits();
      row.oldUserId = row.userId;
      row.editing = true;
    };

    const saveRow = async (row) => {
      try {
        row.editing = false;
        console.log(row);
        await axios.post(`http://localhost:8000/adminUsers/save`, row);
        ElMessage.success('保存成功!');
      } catch (error) {
        console.error('保存失败:', error);
        ElMessage.error('保存失败!');
        await fetchUserData();
      }
    };

    const cancelEdit = (row) => {
      row.editing = false;
      fetchUserData();
    };

    const cancelAllEdits = () => {
      filteredData.value.forEach(item => {
        item.editing = false;
      });
    };

    const deleteRow = async (row) => {
      try {
        await ElMessageBox.confirm('此操作将永久删除该条记录, 是否继续?', '提示', {
          confirmButtonText: '确定',
          cancelButtonText: '取消',
          type: 'warning'
        });
        console.log(row);
        await axios.post(`http://localhost:8000/adminUsers/delete`, row);
        await fetchUserData();
        ElMessage.success('删除成功!');
      } catch (error) {
        console.error('删除失败:', error);
        ElMessage.error('删除失败!');
      }
    };

    const filteredTableData = () => {
      if (!searchQuery.value) {
        filteredData.value = tableData.value.slice();
      } else {
        filteredData.value = tableData.value.filter(item =>
            Object.values(item).some(value =>
                String(value).toLowerCase().includes(searchQuery.value.toLowerCase())
            )
        );
      }
      handlePageChange(currentPage.value);
    };

    const handlePageChange = (page) => {
      currentPage.value = page;
      updateCurrentTableData();
    };

    const updateCurrentTableData = () => {
      const start = (currentPage.value - 1) * pageSize.value;
      const end = start + pageSize.value;
      currentTableData.value = filteredData.value.slice(start, end);
    };

    onMounted(fetchUserData);

    return {
      searchQuery,
      tableData,
      filteredData,
      currentTableData,
      addDialogVisible,
      newUser,
      fetchUserData,
      openAddDialog,
      addFlight,
      editRow,
      saveRow,
      cancelEdit,
      cancelAllEdits,
      deleteRow,
      filteredTableData,
      currentPage,
      pageSize,
      handlePageChange
    };
  }
};
</script>

<style scoped>
.centered-button {
  display: flex;
  align-items: center;
  justify-content: center;
}
</style>
