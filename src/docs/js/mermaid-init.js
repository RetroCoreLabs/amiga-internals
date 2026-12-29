// Material for MkDocs draws the diagrams itself and gives them the colours of the light or dark page. It does that to
// the text in the boxes too, also where a diagram has chosen its own: light text on light boxes, dark text on dark ones.
// These lines, added to its style, let the text in a box have the colour of the box's class
// (.github/DIAGRAM-COLOURS.md), and make the arrows easier to see.
const boxTextKeepsItsColour = `
  .node .nodeLabel p { color: inherit; font-weight: 500; }
  .edgePath .path, .flowchart-link, .transition { stroke-width: 2px; }
`;
const initializeMermaid = mermaid.initialize;
mermaid.initialize = function (settings) {
  initializeMermaid.call(mermaid, { ...settings, themeCSS: (settings.themeCSS || "") + boxTextKeepsItsColour });
};
