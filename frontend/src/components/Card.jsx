export default function Card({ icon, label, text, color }) {
  return (
    <div style={{
      background: "rgba(255,255,255,0.04)",
      border: "1px solid rgba(255,255,255,0.08)",
      borderRadius: "14px",
      padding: "16px 18px",
      marginBottom: "10px",
      transition: "border-color 0.2s",
    }}
    onMouseEnter={e => e.currentTarget.style.borderColor = color + "44"}
    onMouseLeave={e => e.currentTarget.style.borderColor = "rgba(255,255,255,0.08)"}
    >
      <div style={{ display: "flex", alignItems: "center", gap: "10px", marginBottom: "8px" }}>
        <span style={{ fontSize: "22px" }}>{icon}</span>
        <span style={{ color, fontWeight: "700", fontSize: "14px" }}>{label}</span>
      </div>
      <div style={{ color: "#bbb", fontSize: "13.5px", lineHeight: "1.65" }}>{text}</div>
    </div>
  );
}
