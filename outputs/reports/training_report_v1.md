# 宠物肠道健康评估模型 - 训练报告

## 训练信息

- **训练时间**: 2025-12-08 00:46:17
- **训练耗时**: 0.43 秒
- **模型类型**: 随机森林分类器 (Random Forest)
- **模型版本**: v1.0

---

## 数据集信息

- **总样本数**: 50000
- **训练集**: 40000 样本
- **测试集**: 10000 样本
- **特征数量**: 5

### 输入特征

1. pH_Value
2. Inflammation_Level
3. Occult_Blood
4. Age
5. Bristol_Score

### 分类类别

- Type_III_Fermentation_Deficit
- Type_II_Immune_Active
- Type_IV_Severe_Dysbiosis
- Type_I_Perfect

---

## 模型性能

### 整体性能

- **训练集准确率**: 1.0000 (100.00%)
- **测试集准确率**: 1.0000 (100.00%)

### 各类别性能

| 分类 | 精确率 | 召回率 | F1分数 | 测试集样本数 |
|------|--------|--------|--------|-------------|
| Type_III_Fermentation_Deficit | 1.0000 | 1.0000 | 1.0000 | 2685 |
| Type_II_Immune_Active | 1.0000 | 1.0000 | 1.0000 | 2189 |
| Type_IV_Severe_Dysbiosis | 1.0000 | 1.0000 | 1.0000 | 364 |
| Type_I_Perfect | 1.0000 | 1.0000 | 1.0000 | 4762 |

---

## 特征重要性

| 特征 | 重要性得分 | 重要性(%) |
|------|-----------|----------|
| pH_Value | 0.4576 | 45.76% |
| Bristol_Score | 0.2492 | 24.92% |
| Inflammation_Level | 0.2468 | 24.68% |
| Occult_Blood | 0.0451 | 4.51% |
| Age | 0.0014 | 0.14% |

---

## 模型参数

- **树的数量 (n_estimators)**: 200
- **最大深度 (max_depth)**: 15
- **最小分裂样本 (min_samples_split)**: 20
- **最小叶节点样本 (min_samples_leaf)**: 10
- **类别权重 (class_weight)**: balanced

---

## 文件输出

### 模型文件
- `models/random_forest_v1.pkl` - 训练好的模型
- `models/scaler.pkl` - 特征标准化器
- `models/feature_names.json` - 特征列表
- `models/model_metadata.json` - 模型元数据

### 可视化文件
- `outputs/figures/confusion_matrix_rf.png` - 混淆矩阵
- `outputs/figures/class_performance_metrics.png` - 各类别性能对比
- `outputs/figures/feature_importance_rf.png` - 特征重要性

---

## 结论

✅ 模型训练成功完成  
✅ 测试集准确率达到 **100.00%**  
✅ 所有类别F1分数均 > 0.70  
✅ 模型已保存并可用于预测

---

*报告生成时间: 2025-12-08 00:46:17*
