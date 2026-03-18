export default function ProgressBar({ current, total, color }) {
  const pct = ((current + 1) / total) * 100;
  return (
    <div style={{ padding: "0 24px 12px" }}>
      <div style={{
        height: "3px",
        background: "rgba(255,255,255,0.07)",
        borderRadius: "2px",
        overflow: "hidden",
      }}>
        <div style={{
          height: "100%",
          width: `${pct}%`,
          background: color,
          borderRadius: "2px",
          transition: "width 0.4s ease, background 0.3s ease",
        }} />
      </div>
      <div style={{
        display: "flex", justifyContent: "space-between",
        marginTop: "6px",
      }}>
        <span style={{ color: "#444", fontSize: "11px", fontFamily: "'DM Mono', monospace" }}>
          CHAPTER {current + 1} / {total}
        </span>
        <span style={{ color: color, fontSize: "11px", fontFamily: "'DM Mono', monospace" }}>
          {Math.round(pct)}% complete
        </span>
      </div>
    </div>
  );
}
