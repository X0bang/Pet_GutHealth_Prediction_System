import React, { useState } from 'react';
import { Container, Grid, Snackbar, Alert } from '@mui/material';
import PredictionForm from '../components/PredictionForm';
import ResultDisplay from '../components/ResultDisplay';
import { predict } from '../services/api';

const Home = () => {
  const [result, setResult] = useState(null);
  const [loading, setLoading] = useState(false);
  const [snackbar, setSnackbar] = useState({ open: false, message: '', severity: 'info' });

  const handlePredict = async (data) => {
    setLoading(true);
    try {
      const response = await predict(data);
      
      // 关键修复：使用 response.data
      if (response.success && response.data) {
        setResult(response.data);
        setSnackbar({ open: true, message: '评估成功！', severity: 'success' });
      } else {
        throw new Error(response.message || '评估失败');
      }
    } catch (error) {
      setSnackbar({ open: true, message: '评估失败: ' + error.message, severity: 'error' });
    } finally {
      setLoading(false);
    }
  };

  return (
    <Container maxWidth="lg" sx={{ mt: 4, mb: 4 }}>
      <Grid container spacing={3}>
        <Grid item xs={12} md={5}>
          <PredictionForm onSubmit={handlePredict} loading={loading} />
        </Grid>
        <Grid item xs={12} md={7}>
          <ResultDisplay result={result} />
        </Grid>
      </Grid>

      <Snackbar
        open={snackbar.open}
        autoHideDuration={6000}
        onClose={() => setSnackbar({ ...snackbar, open: false })}
      >
        <Alert severity={snackbar.severity}>{snackbar.message}</Alert>
      </Snackbar>
    </Container>
  );
};

export default Home;
