import React, { useState, useEffect } from 'react';
import {
  Box,
  TextField,
  Button,
  Paper,
  Typography,
  Grid,
  MenuItem,
  Alert,
} from '@mui/material';
import { Science as ScienceIcon } from '@mui/icons-material';
import { getPets } from '../services/api';

const PredictionForm = ({ onSubmit, loading }) => {
  const [formData, setFormData] = useState({
    pet_id: '',
    ph_value: '',
    inflammation_level: '',
    occult_blood: '',
    age: '',
    bristol_score: '',
  });

  const [pets, setPets] = useState([]);
  const [errors, setErrors] = useState({});

  useEffect(() => {
    loadPets();
  }, []);

  const loadPets = async () => {
    try {
      const data = await getPets();
      setPets(Array.isArray(data) ? data : data.results || []);
    } catch (error) {
      console.error('加载宠物列表失败:', error);
    }
  };

  const handleChange = (e) => {
    const { name, value } = e.target;
    setFormData(prev => ({ ...prev, [name]: value }));
    // 清除该字段的错误
    if (errors[name]) {
      setErrors(prev => ({ ...prev, [name]: '' }));
    }
  };

  const validate = () => {
    const newErrors = {};
    
    const ph = parseFloat(formData.ph_value);
    if (!formData.ph_value || isNaN(ph) || ph < 3 || ph > 10) {
      newErrors.ph_value = 'pH值必须在3.0-10.0之间';
    }

    const inflammation = parseFloat(formData.inflammation_level);
    if (!formData.inflammation_level || isNaN(inflammation) || inflammation < 0 || inflammation > 15) {
      newErrors.inflammation_level = '炎症水平必须在0.0-15.0之间';
    }

    const occult = parseInt(formData.occult_blood);
    if (formData.occult_blood === '' || ![0, 1].includes(occult)) {
      newErrors.occult_blood = '请选择隐血状态';
    }

    const age = parseInt(formData.age);
    if (!formData.age || isNaN(age) || age < 1 || age > 20) {
      newErrors.age = '年龄必须在1-20岁之间';
    }

    const bristol = parseInt(formData.bristol_score);
    if (!formData.bristol_score || isNaN(bristol) || bristol < 1 || bristol > 7) {
      newErrors.bristol_score = '布里斯托分型必须在1-7之间';
    }

    setErrors(newErrors);
    return Object.keys(newErrors).length === 0;
  };

  const handleSubmit = (e) => {
    e.preventDefault();
    if (validate()) {
      const submitData = {
        ...formData,
        pet_id: formData.pet_id || undefined,
        ph_value: parseFloat(formData.ph_value),
        inflammation_level: parseFloat(formData.inflammation_level),
        occult_blood: parseInt(formData.occult_blood),
        age: parseInt(formData.age),
        bristol_score: parseInt(formData.bristol_score),
      };
      onSubmit(submitData);
    }
  };

  const fillExample = () => {
    setFormData({
      pet_id: pets.length > 0 ? pets[0].id : '',
      ph_value: '6.5',
      inflammation_level: '2.0',
      occult_blood: '0',
      age: '5',
      bristol_score: '4',
    });
    setErrors({});
  };

  return (
    <Paper elevation={3} sx={{ p: 3 }}>
      <Typography variant="h6" gutterBottom sx={{ display: 'flex', alignItems: 'center', gap: 1 }}>
        <ScienceIcon color="primary" />
        肠道健康评估
      </Typography>

      <Box component="form" onSubmit={handleSubmit} sx={{ mt: 2 }}>
        <Grid container spacing={2}>
          {pets.length > 0 && (
            <Grid item xs={12}>
              <TextField
                select
                fullWidth
                label="选择宠物（可选）"
                name="pet_id"
                value={formData.pet_id}
                onChange={handleChange}
              >
                <MenuItem value="">不选择</MenuItem>
                {pets.map(pet => (
                  <MenuItem key={pet.id} value={pet.id}>
                    {pet.name} - {pet.breed} ({pet.age}岁)
                  </MenuItem>
                ))}
              </TextField>
            </Grid>
          )}

          <Grid item xs={12} sm={6}>
            <TextField
              fullWidth
              required
              label="pH值"
              name="ph_value"
              type="number"
              inputProps={{ step: '0.1', min: 3, max: 10 }}
              value={formData.ph_value}
              onChange={handleChange}
              error={!!errors.ph_value}
              helperText={errors.ph_value || '范围: 3.0-10.0'}
            />
          </Grid>

          <Grid item xs={12} sm={6}>
            <TextField
              fullWidth
              required
              label="炎症水平"
              name="inflammation_level"
              type="number"
              inputProps={{ step: '0.1', min: 0, max: 15 }}
              value={formData.inflammation_level}
              onChange={handleChange}
              error={!!errors.inflammation_level}
              helperText={errors.inflammation_level || '范围: 0.0-15.0'}
            />
          </Grid>

          <Grid item xs={12} sm={6}>
            <TextField
              select
              fullWidth
              required
              label="隐血"
              name="occult_blood"
              value={formData.occult_blood}
              onChange={handleChange}
              error={!!errors.occult_blood}
              helperText={errors.occult_blood || '0=阴性, 1=阳性'}
            >
              <MenuItem value={0}>阴性</MenuItem>
              <MenuItem value={1}>阳性</MenuItem>
            </TextField>
          </Grid>

          <Grid item xs={12} sm={6}>
            <TextField
              fullWidth
              required
              label="年龄（岁）"
              name="age"
              type="number"
              inputProps={{ min: 1, max: 20 }}
              value={formData.age}
              onChange={handleChange}
              error={!!errors.age}
              helperText={errors.age || '范围: 1-20'}
            />
          </Grid>

          <Grid item xs={12}>
            <TextField
              fullWidth
              required
              label="布里斯托分型"
              name="bristol_score"
              type="number"
              inputProps={{ min: 1, max: 7 }}
              value={formData.bristol_score}
              onChange={handleChange}
              error={!!errors.bristol_score}
              helperText={errors.bristol_score || '范围: 1-7 (1=硬结, 4=正常, 7=水样)'}
            />
          </Grid>

          <Grid item xs={12}>
            <Box sx={{ display: 'flex', gap: 2 }}>
              <Button
                type="submit"
                variant="contained"
                fullWidth
                disabled={loading}
                sx={{ flex: 1 }}
              >
                {loading ? '评估中...' : '🔍 开始评估'}
              </Button>
              <Button
                variant="outlined"
                onClick={fillExample}
                disabled={loading}
              >
                示例数据
              </Button>
            </Box>
          </Grid>
        </Grid>
      </Box>
    </Paper>
  );
};

export default PredictionForm;
