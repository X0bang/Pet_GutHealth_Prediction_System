import React from 'react';
import {
  Box,
  Paper,
  Typography,
  Grid,
  Card,
  CardContent,
  Chip,
  List,
  ListItem,
  ListItemText,
  LinearProgress,
  Alert,
} from '@mui/material';
import {
  CheckCircle as CheckCircleIcon,
  Warning as WarningIcon,
  Error as ErrorIcon,
} from '@mui/icons-material';

const ResultDisplay = ({ result }) => {
  if (!result) {
    return (
      <Paper elevation={3} sx={{ p: 3, textAlign: 'center' }}>
        <Typography color="text.secondary">
          请填写左侧表单并点击"开始评估"查看结果
        </Typography>
      </Paper>
    );
  }

  const { classification, scores_5d, overall_score, recommendations, radar_chart_url } = result.data;

  // 根据分类类型选择图标和颜色
  const getTypeIcon = (type) => {
    if (type.includes('Perfect')) return <CheckCircleIcon color="success" />;
    if (type.includes('II') || type.includes('Sub')) return <WarningIcon color="warning" />;
    return <ErrorIcon color="error" />;
  };

  const getScoreColor = (score) => {
    if (score >= 90) return 'success';
    if (score >= 70) return 'warning';
    return 'error';
  };

  return (
    <Box>
      {/* 分类结果 */}
      <Paper elevation={3} sx={{ p: 3, mb: 2 }}>
        <Box sx={{ display: 'flex', alignItems: 'center', gap: 2, mb: 2 }}>
          {getTypeIcon(classification.type)}
          <div>
            <Typography variant="h5">
              {classification.type_chinese}
            </Typography>
            <Typography variant="body2" color="text.secondary">
              置信度: {(classification.confidence * 100).toFixed(1)}%
            </Typography>
          </div>
        </Box>
        <LinearProgress 
          variant="determinate" 
          value={classification.confidence * 100} 
          color={classification.confidence > 0.8 ? 'success' : 'warning'}
          sx={{ height: 8, borderRadius: 4 }}
        />
      </Paper>

      {/* 综合评分 */}
      <Paper elevation={3} sx={{ p: 3, mb: 2, textAlign: 'center' }}>
        <Typography variant="h3" color="primary">
          {overall_score.toFixed(1)}
        </Typography>
        <Typography variant="body1" color="text.secondary">
          综合健康评分
        </Typography>
      </Paper>

      {/* 5D评分 */}
      <Paper elevation={3} sx={{ p: 3, mb: 2 }}>
        <Typography variant="h6" gutterBottom>
          5D健康评分
        </Typography>
        <Grid container spacing={2}>
          {[
            { key: 'digestive_power', label: '消化力' },
            { key: 'immunity', label: '免疫力' },
            { key: 'mucosal_integrity', label: '黏膜完整性' },
            { key: 'bowel_regularity', label: '排便规律性' },
            { key: 'microbiota_diversity', label: '菌群多样性' },
          ].map(({ key, label }) => (
            <Grid item xs={12} key={key}>
              <Box sx={{ mb: 1 }}>
                <Box sx={{ display: 'flex', justifyContent: 'space-between', mb: 0.5 }}>
                  <Typography variant="body2">{label}</Typography>
                  <Typography variant="body2" fontWeight="bold">
                    {scores_5d[key].toFixed(1)}
                  </Typography>
                </Box>
                <LinearProgress
                  variant="determinate"
                  value={scores_5d[key]}
                  color={getScoreColor(scores_5d[key])}
                  sx={{ height: 6, borderRadius: 3 }}
                />
              </Box>
            </Grid>
          ))}
        </Grid>
      </Paper>

      {/* 雷达图 */}
      {radar_chart_url && (
        <Paper elevation={3} sx={{ p: 3, mb: 2 }}>
          <Typography variant="h6" gutterBottom>
            健康雷达图
          </Typography>
          <Box sx={{ textAlign: 'center' }}>
            <img
              src={`${process.env.REACT_APP_API_URL}${radar_chart_url}`}
              alt="健康雷达图"
              style={{ maxWidth: '100%', height: 'auto' }}
            />
          </Box>
        </Paper>
      )}

      {/* 健康建议 */}
      <Paper elevation={3} sx={{ p: 3 }}>
        <Typography variant="h6" gutterBottom>
          健康建议
        </Typography>
        <List>
          {recommendations.map((rec, index) => (
            <ListItem key={index}>
              <ListItemText primary={rec} />
            </ListItem>
          ))}
        </List>
      </Paper>
    </Box>
  );
};

export default ResultDisplay;
