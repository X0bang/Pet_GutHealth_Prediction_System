import React from 'react';
import { BrowserRouter, Routes, Route, Navigate } from 'react-router-dom';
import { ThemeProvider, createTheme, CssBaseline, AppBar, Toolbar, Typography, Button, Container } from '@mui/material';
import { Pets as PetsIcon } from '@mui/icons-material';
import Login from './pages/Login';
import Home from './pages/Home';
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
              <Button color="inherit" onClick={logout}>登出</Button>
            </Toolbar>
          </AppBar>
        )}

        <Routes>
          <Route path="/login" element={<Login />} />
          <Route path="/" element={<PrivateRoute><Home /></PrivateRoute>} />
        </Routes>
      </BrowserRouter>
    </ThemeProvider>
  );
}

export default App;
