import React from "react";
import { BrowserRouter, Routes, Route } from "react-router";
import Connect from "./components/Connect";
import Dashboard from "./components/Dashboard";

export default function App() {
  return (
      <Routes>
        <Route index element={<Connect />} />
        <Route path="dashboard" element={<Dashboard />} />
      </Routes>
  );
}
