# {{ .Title }}
{{ with .Params.tagline }}
{{ . }}
{{ end }}
{{ range site.Sections.ByWeight -}}
- [{{ .Params.menutitle | default .Title }}]({{ partial "markdown-url.html" . }})
{{ end -}}
