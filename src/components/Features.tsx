import React from "react";

const features = [
  { title: "Live Decisions", desc: "Bias, confidence, and regime updated in real-time." },
  { title: "Macro Integration", desc: "Stay informed on CPI, FOMC, and other market-moving events." },
  { title: "Probability Calibration", desc: "AI-calibrated confidence metrics for smarter decisions." },
  { title: "Session Awareness", desc: "London, NY, and Asia market sessions built-in." },
];

const Features: React.FC = () => {
  return (
    <section className="py-20 px-6 bg-gray-50 text-center">
      <h2 className="text-3xl font-bold mb-12">Features</h2>
      <div className="grid md:grid-cols-2 lg:grid-cols-4 gap-8">
        {features.map((f) => (
          <div key={f.title} className="bg-white p-6 rounded-lg shadow hover:shadow-lg transition">
            <h3 className="text-xl font-semibold mb-2">{f.title}</h3>
            <p>{f.desc}</p>
          </div>
        ))}
      </div>
    </section>
  );
};

export default Features;
