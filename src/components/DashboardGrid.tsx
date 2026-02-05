import React from "react";
import BiasCard from "./BiasCard";
import RegimeLegend from "./RegimeLegend";
import { Decision } from "../types";

interface Props {
  decisions: Decision[];
}

const DashboardGrid: React.FC<Props> = ({ decisions }) => {
  return (
    <div className="p-4">
      <RegimeLegend />

      <div className="grid grid-cols-1 sm:grid-cols-2 md:grid-cols-3 lg:grid-cols-4 gap-4">
        {decisions.map((d) => (
          <BiasCard key={d.symbol} decision={d} />
        ))}
      </div>
    </div>
  );
};

export default DashboardGrid;
