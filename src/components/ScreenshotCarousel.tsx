import React from "react";

const screenshots = [
  "/screenshots/dashboard1.png",
  "/screenshots/dashboard2.png",
  "/screenshots/dashboard3.png",
];

const ScreenshotCarousel: React.FC = () => {
  return (
    <section className="py-20 px-6 text-center">
      <h2 className="text-3xl font-bold mb-8">Live Dashboard Preview</h2>
      <div className="flex overflow-x-auto gap-4">
        {screenshots.map((src, idx) => (
          <img key={idx} src={src} alt={`Dashboard ${idx + 1}`} className="w-80 rounded-lg shadow" />
        ))}
      </div>
    </section>
  );
};

export default ScreenshotCarousel;
