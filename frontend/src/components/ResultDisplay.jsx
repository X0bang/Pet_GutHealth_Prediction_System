import React from 'react';
import {
  Paper,
  Typography,
  Box,
  LinearProgress,
  List,
  ListItem,
  ListItemText,
} from '@mui/material';
import {
  CheckCircle as CheckCircleIcon,
  Warning as WarningIcon,
  Error as ErrorIcon,
  HelpOutline as HelpOutlineIcon,
} from '@mui/icons-material';

const API_URL = process.env.REACT_APP_API_URL || 'http://localhost:8000';

const ResultDisplay = ({ result }) => {
  if (!result) {
    return (
      <Paper sx={{ p: 3, textAlign: 'center' }}>
        <Typography variant="body1" color="text.secondary">
          填写参数后点击"开始评估"查看结果
        </Typography>
      </Paper>
    );
  }

  const getTypeIcon = (type) => {
    // 添加空值检查
    if (!type) return <HelpOutlineIcon sx={{ fontSize: 60 }} />;
    
    if (type.includes('Perfect') || type.includes('完美')) {
      return <CheckCircleIcon color="success" sx={{ fontSize: 60 }} />;
    } else if (type.includes('Critical') || type.includes('危急') || type.includes('Severe') || type.includes('严重')) {
      return <ErrorIcon color="error" sx={{ fontSize: 60 }} />;
    } else {
      return <WarningIcon color="warning" sx={{ fontSize: 60 }} />;
    }
  };

  const getScoreColor = (score) => {
    if (score >= 90) return 'success';
    if (score >= 70) return 'warning';
    return 'error';
  };

  return (
    <Box>
      {/* 分类结果 */}
      <Paper sx={{ p: 3, mb: 2, textAlign: 'center' }}>
        {getTypeIcon(result.classification_chinese)}
        <Typography variant="h5" sx={{ mt: 2 }}>
          {result.classification_chinese || '未知分类'}
        </Typography>
        <Box sx={{ mt: 2 }}>
          <Typography variant="body2" color="text.secondary">
            置信度
          </Typography>
          <LinearProgress
            variant="determinate"
            value={(result.confidence || 0) * 100}
            sx={{ height: 10, borderRadius: 5, mt: 1 }}
          />
          <Typography variant="h6" sx={{ mt: 1 }}>
            {((result.confidence || 0) * 100).toFixed(1)}%
          </Typography>
        </Box>
      </Paper>

      {/* 综合评分 */}
      <Paper sx={{ p: 3, mb: 2, textAlign: 'center' }}>
        <Typography variant="h6" color="text.secondary">
          综合健康评分
        </Typography>
        <Typography variant="h2" color="primary" sx={{ my: 2 }}>
          {(result.overall_score || 0).toFixed(1)}
        </Typography>
        <Typography variant="body2" color="text.secondary">
          / 100
        </Typography>
      </Paper>

      {/* 5D评分 */}
      <Paper sx={{ p: 3, mb: 2 }}>
        <Typography variant="h6" gutterBottom>
          五维健康评分
        </Typography>
        <Box sx={{ mt: 2 }}>
          {[
            { key: 'digestive_power', label: '消化力' },
            { key: 'immunity', label: '免疫力' },
            { key: 'mucosal_integrity', label: '黏膜完整性' },
            { key: 'bowel_regularity', label: '排便规律性' },
            { key: 'microbiota_diversity', label: '菌群多样性' },
          ].map(({ key, label }) => {
            const score = result[key] || 0;
            return (
              <Box key={key} sx={{ mb: 2 }}>
                <Box sx={{ display: 'flex', justifyContent: 'space-between', mb: 1 }}>
                  <Typography variant="body2">{label}</Typography>
                  <Typography variant="body2" fontWeight="bold">
                    {score.toFixed(1)}
                  </Typography>
                </Box>
                <LinearProgress
                  variant="determinate"
                  value={score}
                  color={getScoreColor(score)}
                  sx={{ height: 8, borderRadius: 4 }}
                />
              </Box>
            );
          })}
        </Box>
      </Paper>

      {/* 雷达图 */}
      {result.radar_chart_url && (
        <Paper sx={{ p: 3, mb: 2, textAlign: 'center' }}>
          <Typography variant="h6" gutterBottom>
            健康雷达图
          </Typography>
          <Box
            component="img"
            src={`${API_URL}${result.radar_chart_url}`}
            alt="健康雷达图"
            sx={{ width: '100%', maxWidth: 500, mt: 2 }}
          />
        </Paper>
      )}

      {/* 健康建议 */}
      {result.recommendations && result.recommendations.length > 0 && (
        <Paper sx={{ p: 3 }}>
          <Typography variant="h6" gutterBottom>
            健康建议
          </Typography>
          <List>
            {result.recommendations.map((rec, index) => (
              <ListItem key={index}>
                <ListItemText primary={rec} />
              </ListItem>
            ))}
          </List>
        </Paper>
      )}
    </Box>
  );
};

export default ResultDisplay;
