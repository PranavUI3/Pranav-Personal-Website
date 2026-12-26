import Navbar from "@/components/layout/Navbar";
import Hero from "@/components/sections/Hero";
import About from "@/components/sections/About";

export default function Home() {
  return (
    <main className="min-h-screen">
      <Navbar />
      <Hero />
      <About />
      {/* <section className="container-custom section-padding">
        <h1 className="text-4xl font-bold">
          Welcome to my <span className="gradient-text">personal website.</span>
        </h1>

        <p className="mt-4 text-muted">Building something meaningful.</p>
      </section> */}
    </main>
  );
}
