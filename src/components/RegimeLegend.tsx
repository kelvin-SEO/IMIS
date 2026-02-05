import React from "react";
import { regimeStyles } from "../utils/regime";

const RegimeLegend: React.FC = () => {
  return (
    <div className="bg-white p-4 rounded-xl shadow mb-4">
      <h3 className="font-semibold mb-2">Market Regimes</h3>
      <div className="grid grid-cols-2 md:grid-cols-3 gap-2">
        {Object.entries(regimeStyles).map(([name, style]) => (
          <div key={name} className={`text-xs px-2 py-1 rounded border ${style.color}`}>
            {style.icon} {name}
          </div>
        ))}
      </div>
    </div>
  );
};

export default RegimeLegend;
