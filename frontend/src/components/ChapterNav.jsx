export default function ChapterNav({ chapters, current, onChange }) {
  return (
    <div style={{
      display: "flex", flexWrap: "wrap", gap: "8px",
      justifyContent: "center", padding: "16px 0"
    }}>
      {chapters.map((ch, i) => (
        <button
          key={ch.id}
          onClick={() => onChange(i)}
          style={{
            background: current === i ? ch.color : "rgba(255,255,255,0.07)",
            color: current === i ? "#000" : "#aaa",
            border: `1.5px solid ${current === i ? ch.color : "rgba(255,255,255,0.1)"}`,
            borderRadius: "20px",
            padding: "5px 13px",
            cursor: "pointer",
            fontSize: "12px",
            fontFamily: "'DM Mono', monospace",
            fontWeight: current === i ? "700" : "400",
            transition: "all 0.2s",
          }}
        >
          {ch.emoji} {ch.title}
        </button>
      ))}
    </div>
  );
}
