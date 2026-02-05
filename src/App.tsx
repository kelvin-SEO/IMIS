import React, { useState, useEffect } from "react";
import Header from "./components/Header";
import DashboardGrid from "./components/DashboardGrid";
import { Decision } from "./types";
import { DecisionWebSocket } from "./services/websocket";
import React from "react";
import LandingPage from "./pages/LandingPage";


const App: React.FC = () => {
  const [decisions, setDecisions] = useState<Decision[]>([]);

  useEffect(() => {
    const ws = new DecisionWebSocket("ws://localhost:8000/api/ws/decisions", (decision) => {
      setDecisions((prev) => {
        const index = prev.findIndex((d) => d.symbol === decision.symbol);
        if (index >= 0) {
          // Replace old decision
          const newArr = [...prev];
          newArr[index] = decision;
          return newArr;
        }
        return [...prev, decision];
      });
    });

    return () => ws.close();
  }, []);

  return (
    <div className="min-h-screen bg-gray-100">
      <Header />
      <DashboardGrid decisions={decisions} />
    </div>
  );
};

const App: React.FC = () => {
  return <LandingPage />;
};

export default App;
