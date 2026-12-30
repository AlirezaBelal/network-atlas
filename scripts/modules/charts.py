"""Render aggregate review charts locally from fixed Vega-Lite specifications."""
from pathlib import Path

import vl_convert


def write_chart(path: Path, title: str, values: list, **spec) -> None:
    chart = {
        "title": title, "width": 720, "height": 440,
        "data": {"values": values}, **spec,
    }
    path.write_bytes(vl_convert.vegalite_to_png(chart, allowed_base_urls=[]))


def counts_pie(frame, field, path, title):
    counts = frame[field].value_counts()
    values = [{"label": str(label), "count": int(n), "share": n / counts.sum()}
              for label, n in counts.items()]
    write_chart(path, title, values,
                encoding={"theta": {"field": "count", "type": "quantitative", "stack": True}},
                layer=[
                    {"mark": "arc", "encoding": {"color": {"field": "label", "type": "nominal", "title": field}}},
                    {"mark": {"type": "text", "radius": 120}, "encoding": {"text": {"field": "share", "type": "quantitative", "format": ".1%"}}},
                ])


def counts_bar(frame, field, path, title, group=None):
    fields = [field, group] if group else [field]
    counts = frame.groupby(fields).size().reset_index(name="Connections")
    encoding = {"x": {"field": field, "type": "nominal"},
                "y": {"field": "Connections", "type": "quantitative"}}
    if group:
        encoding["xOffset"] = {"field": group}
        encoding["color"] = {"field": group, "type": "nominal"}
    write_chart(path, title, counts.to_dict("records"), mark="bar", encoding=encoding)
