import { useState } from "react";
import { chapters } from "./data/chapters";
import ChapterNav from "./components/ChapterNav";
import Card from "./components/Card";
import KeyPoints from "./components/KeyPoints";
import DeepDive from "./components/DeepDive";
import ProgressBar from "./components/ProgressBar";

export default function App() {
  const [current, setCurrent] = useState(0);
  const [showNav, setShowNav] = useState(false);
  const ch = chapters[current];

  const goTo = (i) => {
    setCurrent(i);
    setShowNav(false);
    window.scrollTo({ top: 0, behavior: "smooth" });
  };

  return (
    <div style={{ minHeight: "100vh", background: "#0e0e0e", color: "#eee" }}>

      {/* ── Header ── */}
      <div style={{
        background: "linear-gradient(135deg, #111 0%, #1a1a1a 100%)",
        borderBottom: "1px solid rgba(255,255,255,0.07)",
        position: "sticky",
        top: 0,
        zIndex: 100,
      }}>
        <div style={{ maxWidth: "860px", margin: "0 auto" }}>
          {/* Title Row */}
          <div style={{
            display: "flex", alignItems: "center", justifyContent: "space-between",
            padding: "16px 24px 12px",
          }}>
            <div style={{ display: "flex", alignItems: "center", gap: "12px" }}>
              <span style={{ fontSize: "26px" }}>🏗️</span>
              <div>
                <h1 style={{
                  margin: 0, fontSize: "20px", fontWeight: "800",
                  color: "#fff", letterSpacing: "-0.5px"
                }}>
                  Microservices — Simply Explained
                </h1>
                <div style={{
                  color: "#555", fontSize: "11px",
                  fontFamily: "'DM Mono', monospace", marginTop: "2px"
                }}>
                  50 concepts · 10 chapters · 1 clear picture
                </div>
              </div>
            </div>
            {/* Hamburger for mobile nav toggle */}
            <button
              onClick={() => setShowNav(v => !v)}
              style={{
                background: "rgba(255,255,255,0.06)",
                border: "1px solid rgba(255,255,255,0.1)",
                borderRadius: "8px",
                color: "#aaa",
                cursor: "pointer",
                padding: "6px 10px",
                fontSize: "13px",
                fontFamily: "'DM Mono', monospace",
              }}
            >
              {showNav ? "✕ Close" : "☰ Chapters"}
            </button>
          </div>

          {/* Chapter Nav — collapsible */}
          {showNav && (
            <ChapterNav chapters={chapters} current={current} onChange={goTo} />
          )}

          {/* Progress Bar */}
          <ProgressBar current={current} total={chapters.length} color={ch.color} />
        </div>
      </div>

      {/* ── Main ── */}
      <div style={{ maxWidth: "860px", margin: "0 auto", padding: "28px 20px 80px" }}>

        {/* Chapter Hero */}
        <div style={{
          background: `linear-gradient(135deg, ${ch.bg} 0%, #111 100%)`,
          border: `1px solid ${ch.color}33`,
          borderRadius: "20px",
          padding: "28px 28px 22px",
          marginBottom: "22px",
          position: "relative",
          overflow: "hidden",
        }}>
          <div style={{
            position: "absolute", right: "-10px", top: "-10px",
            fontSize: "110px", opacity: "0.07", lineHeight: 1,
            userSelect: "none",
          }}>{ch.emoji}</div>

          <div style={{
            display: "inline-block",
            background: `${ch.color}22`,
            border: `1px solid ${ch.color}55`,
            color: ch.color,
            borderRadius: "8px",
            padding: "3px 10px",
            fontSize: "11px",
            fontFamily: "'DM Mono', monospace",
            marginBottom: "10px",
            letterSpacing: "0.08em",
          }}>
            CHAPTER {current + 1} OF {chapters.length}
          </div>

          <h2 style={{
            margin: "0 0 4px", fontSize: "28px", fontWeight: "800", color: "#fff"
          }}>
            {ch.emoji} {ch.title}
          </h2>
          <div style={{ color: "#777", fontSize: "13px", marginBottom: "16px" }}>
            {ch.subtitle}
          </div>

          <div style={{
            background: `${ch.color}15`,
            border: `1px solid ${ch.color}30`,
            borderRadius: "10px",
            padding: "12px 16px",
            color: ch.color,
            fontSize: "13.5px",
            fontStyle: "italic",
          }}>
            🎯 Analogy: <strong>{ch.content.analogy}</strong>
          </div>
        </div>

        {/* Cards */}
        <div>
          {ch.content.simple.map((item, i) => (
            <Card key={i} color={ch.color} {...item} />
          ))}
        </div>

        {/* Key Points */}
        <KeyPoints points={ch.content.keyPoints} color={ch.color} />

        {/* Deep Dive */}
        <DeepDive
          deepDive={ch.content.deepDive}
          tradeoffs={ch.content.tradeoffs}
          color={ch.color}
        />

        {/* Navigation */}
        <div style={{
          display: "flex", justifyContent: "space-between",
          marginTop: "32px", gap: "12px"
        }}>
          <button
            onClick={() => goTo(Math.max(0, current - 1))}
            disabled={current === 0}
            style={{
              flex: 1, padding: "13px",
              background: current === 0 ? "rgba(255,255,255,0.03)" : "rgba(255,255,255,0.07)",
              border: "1px solid rgba(255,255,255,0.1)",
              color: current === 0 ? "#333" : "#bbb",
              borderRadius: "10px",
              cursor: current === 0 ? "default" : "pointer",
              fontSize: "13px", fontFamily: "inherit",
              transition: "all 0.2s",
            }}
          >
            ← Previous
          </button>

          {/* Dot Indicators */}
          <div style={{
            display: "flex", alignItems: "center", gap: "5px",
            padding: "0 10px", flexShrink: 0,
          }}>
            {chapters.map((_, i) => (
              <div
                key={i}
                onClick={() => goTo(i)}
                style={{
                  width: i === current ? "20px" : "6px",
                  height: "6px",
                  borderRadius: "3px",
                  background: i === current ? ch.color : "rgba(255,255,255,0.15)",
                  cursor: "pointer",
                  transition: "all 0.3s",
                }}
              />
            ))}
          </div>

          <button
            onClick={() => goTo(Math.min(chapters.length - 1, current + 1))}
            disabled={current === chapters.length - 1}
            style={{
              flex: 1, padding: "13px",
              background: current === chapters.length - 1
                ? "rgba(255,255,255,0.03)"
                : `${ch.color}22`,
              border: `1px solid ${current === chapters.length - 1
                ? "rgba(255,255,255,0.1)"
                : ch.color + "55"}`,
              color: current === chapters.length - 1 ? "#333" : ch.color,
              borderRadius: "10px",
              cursor: current === chapters.length - 1 ? "default" : "pointer",
              fontSize: "13px", fontWeight: "600", fontFamily: "inherit",
              transition: "all 0.2s",
            }}
          >
            Next →
          </button>
        </div>

        {/* Chapter complete badge */}
        {current === chapters.length - 1 && (
          <div style={{
            marginTop: "24px",
            background: "linear-gradient(135deg, #001a0f, #0a0a0a)",
            border: "1px solid #55EFC466",
            borderRadius: "16px",
            padding: "24px",
            textAlign: "center",
          }}>
            <div style={{ fontSize: "40px", marginBottom: "10px" }}>🎓</div>
            <div style={{
              color: "#55EFC4", fontWeight: "800",
              fontSize: "18px", marginBottom: "8px"
            }}>
              You've completed the guide!
            </div>
            <div style={{ color: "#888", fontSize: "13px", lineHeight: "1.7" }}>
              You now understand the core concepts behind microservices architecture —
              from communication patterns and resilience to observability and design principles.
            </div>
            <button
              onClick={() => goTo(0)}
              style={{
                marginTop: "16px",
                padding: "10px 24px",
                background: "#55EFC422",
                border: "1px solid #55EFC455",
                color: "#55EFC4",
                borderRadius: "10px",
                cursor: "pointer",
                fontSize: "13px",
                fontFamily: "inherit",
                fontWeight: "600",
              }}
            >
              ↩ Start Over
            </button>
          </div>
        )}
      </div>
    </div>
  );
}
