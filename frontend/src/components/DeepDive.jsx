import { useState } from "react";

function TradeoffBadge({ pro, text }) {
  return (
    <div style={{
      display: "flex", gap: "8px", alignItems: "flex-start",
      marginBottom: "6px",
    }}>
      <span style={{
        flexShrink: 0,
        marginTop: "2px",
        fontSize: "12px",
        color: pro ? "#00B894" : "#FF4757",
      }}>
        {pro ? "✓" : "✗"}
      </span>
      <span style={{ color: "#ccc", fontSize: "13px", lineHeight: "1.5" }}>{text}</span>
    </div>
  );
}

export default function DeepDive({ deepDive, tradeoffs, color }) {
  const [tab, setTab] = useState("explain");

  const tabs = [
    { id: "explain", label: "📖 Explanation" },
    { id: "diagram", label: "🗺️ Diagram" },
    { id: "code", label: "💻 Code" },
    { id: "tradeoffs", label: "⚖️ Trade-offs" },
  ];

  return (
    <div style={{
      marginTop: "24px",
      border: `1px solid ${color}33`,
      borderRadius: "16px",
      overflow: "hidden",
    }}>
      {/* Deep Dive Header */}
      <div style={{
        background: `${color}11`,
        borderBottom: `1px solid ${color}22`,
        padding: "14px 20px",
        display: "flex",
        alignItems: "center",
        gap: "10px",
      }}>
        <span style={{ color, fontSize: "13px", fontFamily: "'DM Mono', monospace", fontWeight: 500 }}>
          DEEP DIVE
        </span>
        <span style={{ color: "#fff", fontSize: "14px", fontWeight: "700" }}>
          {deepDive.title}
        </span>
      </div>

      {/* Tab Bar */}
      <div style={{
        display: "flex",
        borderBottom: "1px solid rgba(255,255,255,0.07)",
        background: "rgba(0,0,0,0.3)",
      }}>
        {tabs.map(t => (
          <button
            key={t.id}
            onClick={() => setTab(t.id)}
            style={{
              flex: 1,
              padding: "10px 6px",
              background: "transparent",
              border: "none",
              borderBottom: tab === t.id ? `2px solid ${color}` : "2px solid transparent",
              color: tab === t.id ? color : "#666",
              cursor: "pointer",
              fontSize: "12px",
              fontFamily: "'DM Mono', monospace",
              transition: "color 0.2s",
            }}
          >
            {t.label}
          </button>
        ))}
      </div>

      {/* Tab Content */}
      <div style={{ padding: "20px" }}>
        {tab === "explain" && (
          <pre style={{
            color: "#ccc", fontSize: "13.5px", lineHeight: "1.8",
            whiteSpace: "pre-wrap", fontFamily: "inherit",
          }}>
            {deepDive.explanation}
          </pre>
        )}

        {tab === "diagram" && (
          <pre style={{
            color: color,
            fontSize: "12px",
            lineHeight: "1.6",
            fontFamily: "'DM Mono', monospace",
            background: "rgba(0,0,0,0.4)",
            padding: "16px",
            borderRadius: "10px",
            overflowX: "auto",
          }}>
            {deepDive.diagram}
          </pre>
        )}

        {tab === "code" && (
          <div>
            <div style={{
              fontFamily: "'DM Mono', monospace",
              fontSize: "11px",
              color: "#666",
              marginBottom: "10px",
            }}>
              {deepDive.codeExample.label}
            </div>
            <pre style={{
              background: "#0d1117",
              border: "1px solid rgba(255,255,255,0.08)",
              borderRadius: "10px",
              padding: "16px",
              color: "#e6edf3",
              fontSize: "12px",
              lineHeight: "1.7",
              fontFamily: "'DM Mono', monospace",
              overflowX: "auto",
            }}>
              {deepDive.codeExample.code}
            </pre>
          </div>
        )}

        {tab === "tradeoffs" && (
          <div>
            <div style={{
              display: "grid",
              gridTemplateColumns: "1fr 1fr",
              gap: "16px",
            }}>
              <div>
                <div style={{
                  color: "#00B894", fontSize: "11px",
                  fontFamily: "'DM Mono', monospace",
                  marginBottom: "12px", letterSpacing: "0.08em"
                }}>
                  PROS
                </div>
                {tradeoffs.filter(t => t.pro).map((t, i) => (
                  <TradeoffBadge key={i} pro text={t.text} />
                ))}
              </div>
              <div>
                <div style={{
                  color: "#FF4757", fontSize: "11px",
                  fontFamily: "'DM Mono', monospace",
                  marginBottom: "12px", letterSpacing: "0.08em"
                }}>
                  CONS
                </div>
                {tradeoffs.filter(t => !t.pro).map((t, i) => (
                  <TradeoffBadge key={i} pro={false} text={t.text} />
                ))}
              </div>
            </div>
          </div>
        )}
      </div>
    </div>
  );
}
