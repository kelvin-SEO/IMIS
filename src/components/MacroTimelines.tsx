import React from "react";
import { Metrics } from "../types";
import { MacroEvent } from "../types";

interface MacroEvent {
  event: string;
  time: string;
  impact: "High" | "Medium" | "Low";
}
const impactColor = {
  High: "bg-red-100 border-red-400",
  Medium: "bg-yellow-100 border-yellow-400",
  Low: "bg-green-100 border-green-400",
};

const MacroTimeline = ({ events }) => (
  <div className="p-4 bg-white rounded-xl shadow">
    <h3 className="font-semibold mb-2">Macro Risk Timeline</h3>

    <ul className="space-y-2">
      {events.map((e, i) => (
        <li
          key={i}
          className={`p-2 border-l-4 ${impactColor[e.impact]}`}
        >
          <p className="font-medium">{e.event}</p>
          <p className="text-xs text-gray-600">
            {new Date(e.time).toUTCString()}
          </p>
        </li>
      ))}
    </ul>
  </div>
);
export default MacroTimeline;