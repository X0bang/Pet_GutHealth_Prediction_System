import React, { useState, useEffect } from 'react';
import {
  Container,
  Grid,
  Paper,
  Typography,
  Card,
  CardContent,
  Box,
  Table,
  TableBody,
  TableCell,
  TableContainer,
  TableHead,
  TableRow,
  Chip,
  CircularProgress,
} from '@mui/material';
import { Pets as PetsIcon, TrendingUp as TrendingUpIcon } from '@mui/icons-material';
import { getMyPetsSummary, getPetPredictions, getPetStatistics } from '../services/api';

const PetHealth = () => {
  const [summary, setSummary] = useState([]);
  const [selectedPet, setSelectedPet] = useState(null);
  const [predictions, setPredictions] = useState([]);
  const [statistics, setStatistics] = useState(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    loadSummary();
  }, []);

  const loadSummary = async () => {
    try {
      const response = await getMyPetsSummary();
      setSummary(response.data || []);
      if (response.data && response.data.length > 0) {
        loadPetDetails(response.data[0].pet.id);
      }
    } catch (error) {
      console.error('加载失败:', error);
    } finally {
      setLoading(false);
    }
  };

  const loadPetDetails = async (petId) => {
    try {
      setSelectedPet(petId);
      const [predResponse, statsResponse] = await Promise.all([
        getPetPredictions(petId),
        getPetStatistics(petId)
      ]);
      setPredictions(predResponse.data || []);
      setStatistics(statsResponse.data || null);
    } catch (error) {
      console.error('加载宠物详情失败:', error);
    }
  };

  if (loading) {
    return (
      <Container sx={{ mt: 4, textAlign: 'center' }}>
        <CircularProgress />
      </Container>
    );
  }

  if (summary.length === 0) {
    return (
      <Container sx={{ mt: 4 }}>
        <Paper sx={{ p: 4, textAlign: 'center' }}>
          <PetsIcon sx={{ fontSize: 60, color: 'text.secondary', mb: 2 }} />
          <Typography variant="h6" color="text.secondary">
            您还没有宠物记录
          </Typography>
          <Typography variant="body2" color="text.secondary" sx={{ mt: 1 }}>
            请先在主页添加宠物并进行健康评估
          </Typography>
        </Paper>
      </Container>
    );
  }

  return (
    <Container maxWidth="lg" sx={{ mt: 4, mb: 4 }}>
      <Typography variant="h4" gutterBottom sx={{ display: 'flex', alignItems: 'center', gap: 1 }}>
        <PetsIcon color="primary" />
        我的宠物健康数据
      </Typography>

      {/* 宠物摘要卡片 */}
      <Grid container spacing={3} sx={{ mb: 4 }}>
        {summary.map((item) => (
          <Grid item xs={12} sm={6} md={4} key={item.pet.id}>
            <Card 
              sx={{ 
                cursor: 'pointer',
                border: selectedPet === item.pet.id ? 2 : 0,
                borderColor: 'primary.main'
              }}
              onClick={() => loadPetDetails(item.pet.id)}
            >
              <CardContent>
                <Typography variant="h6">{item.pet.name}</Typography>
                <Typography variant="body2" color="text.secondary">
                  {item.pet.breed} · {item.pet.age}岁
                </Typography>
                <Box sx={{ mt: 2 }}>
                  <Typography variant="caption" color="text.secondary">
                    评估次数: {item.prediction_count}
                  </Typography>
                  {item.latest_prediction && (
                    <>
                      <Typography variant="body2" sx={{ mt: 1 }}>
                        最近状态: <Chip 
                          label={item.latest_prediction.classification_chinese}
                          size="small"
                          color="primary"
                        />
                      </Typography>
                      <Typography variant="body2">
                        综合评分: {item.latest_prediction.overall_score?.toFixed(1)}
                      </Typography>
                    </>
                  )}
                </Box>
              </CardContent>
            </Card>
          </Grid>
        ))}
      </Grid>

      {/* 统计数据 */}
      {statistics && statistics.total_predictions > 0 && (
        <Paper sx={{ p: 3, mb: 3 }}>
          <Typography variant="h6" gutterBottom>
            <TrendingUpIcon sx={{ verticalAlign: 'middle', mr: 1 }} />
            统计数据
          </Typography>
          <Grid container spacing={2}>
            <Grid item xs={12} sm={6} md={3}>
              <Typography variant="body2" color="text.secondary">总评估次数</Typography>
              <Typography variant="h4">{statistics.total_predictions}</Typography>
            </Grid>
            {statistics.average_scores && (
              <>
                <Grid item xs={12} sm={6} md={3}>
                  <Typography variant="body2" color="text.secondary">平均综合评分</Typography>
                  <Typography variant="h4">{statistics.average_scores.overall?.toFixed(1)}</Typography>
                </Grid>
                <Grid item xs={12} sm={6} md={3}>
                  <Typography variant="body2" color="text.secondary">平均消化力</Typography>
                  <Typography variant="h4">{statistics.average_scores.digestive_power?.toFixed(1)}</Typography>
                </Grid>
                <Grid item xs={12} sm={6} md={3}>
                  <Typography variant="body2" color="text.secondary">平均免疫力</Typography>
                  <Typography variant="h4">{statistics.average_scores.immunity?.toFixed(1)}</Typography>
                </Grid>
              </>
            )}
          </Grid>
        </Paper>
      )}

      {/* 预测历史 */}
      {predictions.length > 0 && (
        <Paper sx={{ p: 3 }}>
          <Typography variant="h6" gutterBottom>
            评估历史
          </Typography>
          <TableContainer>
            <Table>
              <TableHead>
                <TableRow>
                  <TableCell>日期</TableCell>
                  <TableCell>分类</TableCell>
                  <TableCell>综合评分</TableCell>
                  <TableCell>置信度</TableCell>
                </TableRow>
              </TableHead>
              <TableBody>
                {predictions.map((pred) => (
                  <TableRow key={pred.id}>
                    <TableCell>{new Date(pred.created_at).toLocaleString('zh-CN')}</TableCell>
                    <TableCell>
                      <Chip label={pred.classification_chinese} size="small" />
                    </TableCell>
                    <TableCell>{pred.overall_score.toFixed(1)}</TableCell>
                    <TableCell>{(pred.confidence * 100).toFixed(1)}%</TableCell>
                  </TableRow>
                ))}
              </TableBody>
            </Table>
          </TableContainer>
        </Paper>
      )}
    </Container>
  );
};

export default PetHealth;
