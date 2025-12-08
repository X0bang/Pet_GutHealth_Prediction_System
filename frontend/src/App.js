import React from 'react';
import { BrowserRouter, Routes, Route, Navigate } from 'react-router-dom';
import { ThemeProvider, createTheme, CssBaseline, AppBar, Toolbar, Typography, Button, Box } from '@mui/material';
import { Pets as PetsIcon } from '@mui/icons-material';
import Login from './pages/Login';
import Register from './pages/Register';
import Home from './pages/Home';
import PetHealth from './pages/PetHealth';
import { isAuthenticated, logout } from './services/api';

const theme = createTheme({
  palette: {
    primary: { main: '#9c27b0' },
    secondary: { main: '#e91e63' },
  },
});

function PrivateRoute({ children }) {
  return isAuthenticated() ? children : <Navigate to="/login" />;
}

function App() {
  const auth = isAuthenticated();

  return (
    <ThemeProvider theme={theme}>
      <CssBaseline />
      <BrowserRouter>
        {auth && (
          <AppBar position="static">
            <Toolbar>
              <PetsIcon sx={{ mr: 2 }} />
              <Typography variant="h6" sx={{ flexGrow: 1 }}>
                宠物肠道健康评估系统
              </Typography>
              <Button color="inherit" href="/">评估</Button>
              <Button color="inherit" href="/pet-health">我的宠物</Button>
              <Button color="inherit" onClick={logout}>登出</Button>
            </Toolbar>
          </AppBar>
        )}

        <Routes>
          <Route path="/login" element={<Login />} />
          <Route path="/register" element={<Register />} />
          <Route path="/" element={<PrivateRoute><Home /></PrivateRoute>} />
          <Route path="/pet-health" element={<PrivateRoute><PetHealth /></PrivateRoute>} />
        </Routes>
      </BrowserRouter>
    </ThemeProvider>
  );
}

export default App;
