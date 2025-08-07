<script >

import {defineComponent} from "vue";
import SearchBar from "@/components/Main/SearchBar.vue";
import ChinaMap from "@/components/Main/Map.vue";

export default defineComponent({
  components: {SearchBar, ChinaMap}
})
</script>

<template>
  <div class="common-layout">
    <el-container class="main-container">
      <search-bar/>
      <el-main>
          <china-map class="china-map"></china-map>
      </el-main>
    </el-container>
  </div>
</template>

<style scoped lang="less">
.common-layout{
  background-color: #dbe2ef;
  height: 100%;
  width: 100%;
}

.main-container {
  background-color: #2b4b6b;
  height: 100%;
  width: 100%;
}

.el-main{
  background-color: #000;
  height: 100%;
  width: 100%;
}



</style>
