import React from "react";

const tiers = [
  { name: "Analyst", price: "$0", features: ["Access to 2 assets", "Basic bias & regime"] },
  { name: "Professional", price: "$49/mo", features: ["All assets", "Confidence metrics", "Macro events"] },
  { name: "Institutional", price: "$149/mo", features: ["Priority API access", "Full analytics", "Dedicated support"] },
];

const Pricing: React.FC = () => {
  return (
    <section id="pricing" className="py-20 px-6 bg-gray-100 text-center">
      <h2 className="text-3xl font-bold mb-12">Pricing</h2>
      <div className="flex flex-col md:flex-row justify-center gap-8">
        {tiers.map((tier) => (
          <div key={tier.name} className="bg-white p-8 rounded-lg shadow w-full md:w-1/4">
            <h3 className="text-xl font-semibold mb-4">{tier.name}</h3>
            <p className="text-2xl font-bold mb-4">{tier.price}</p>
            <ul className="mb-6">
              {tier.features.map((f) => (
                <li key={f}>• {f}</li>
              ))}
            </ul>
            <button className="bg-indigo-600 text-white px-6 py-3 rounded-lg hover:bg-indigo-700 transition">
              Get Started
            </button>
          </div>
        ))}
      </div>
    </section>
  );
};

export default Pricing;
