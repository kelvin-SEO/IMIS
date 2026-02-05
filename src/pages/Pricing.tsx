import React from "react";

const plans = [
  { name: "Analyst", price: "Free", features: ["Bias", "Regime"] },
  { name: "Professional", price: "$49/mo", features: ["Macro", "Decay"] },
  { name: "Institutional", price: "$199/mo", features: ["Metrics", "API"] }
];

const Pricing = () => (
  <div className="grid md:grid-cols-3 gap-6 p-10">
    {plans.map(p => (
      <div className="border rounded-xl p-6 bg-white">
        <h3 className="font-semibold text-lg">{p.name}</h3>
        <p className="text-2xl mt-2">{p.price}</p>
        <ul className="mt-4 text-sm">
          {p.features.map(f => <li key={f}>✓ {f}</li>)}
        </ul>
        <button className="mt-4 w-full bg-indigo-600 text-white py-2 rounded">
          Get Access
        </button>
      </div>
    ))}
  </div>
);
