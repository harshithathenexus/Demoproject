export default function KeyPoints({ points, color }) {
  return (
    <div style={{
      marginTop: "20px",
      background: "rgba(255,255,255,0.04)",
      border: `1px solid ${color}33`,
      borderRadius: "12px",
      padding: "16px 20px",
    }}>
      <div style={{
        color, fontSize: "11px", fontFamily: "'DM Mono', monospace",
        marginBottom: "10px", letterSpacing: "0.1em"
      }}>
        💡 KEY TAKEAWAYS
      </div>
      {points.map((pt, i) => (
        <div key={i} style={{ display: "flex", gap: "10px", marginBottom: "7px", alignItems: "flex-start" }}>
          <span style={{ color, fontWeight: "bold", marginTop: "1px", flexShrink: 0 }}>→</span>
          <span style={{ color: "#ddd", fontSize: "13px", lineHeight: "1.5" }}>{pt}</span>
        </div>
      ))}
    </div>
  );
}
