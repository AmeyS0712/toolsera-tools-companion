// Usage: <ToolseraEmbed id="rectangle" title="Rectangle calculator" />
// Widget IDs: https://toolsera.tools/embed/catalog.json
export default function ToolseraEmbed({ id = 'circle', title = 'Circle calculator', minHeight = 430 }) {
  return (
    <iframe
      src={`https://toolsera.tools/embed/${encodeURIComponent(id)}`}
      title={title}
      loading="lazy"
      referrerPolicy="strict-origin-when-cross-origin"
      style={{ width: '100%', minHeight, border: 0, borderRadius: 14 }}
    />
  );
}
