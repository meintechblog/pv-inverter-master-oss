# SPDX-License-Identifier: GPL-3.0-only
"""Smoke tests for Venus OS theme and frontend file structure."""

import importlib.resources as r
import re


def _read_static(filename: str) -> str:
    """Read a static file from the package."""
    ref = r.files("pv_inverter_master") / "static" / filename
    return ref.read_text(encoding="utf-8")


def _read_app_bundle() -> str:
    """Read and concatenate every app-*.js file (the former app.js)."""
    static = r.files("pv_inverter_master") / "static"
    parts = sorted(
        p.name for p in static.iterdir()
        if p.name.startswith("app-") and p.name.endswith(".js")
    )
    return "\n".join(_read_static(name) for name in parts)


def test_map_borders_are_pinned_and_integrity_checked():
    js = _read_static("map.js")
    url = re.search(r"\bvar BORDERS_URL = '([^']+)';", js)
    assert url is not None
    assert "@master" not in url[1] and "@main" not in url[1]
    assert url[1].endswith(
        "@34c96bba9c07d2ceb30696c599bb51a5b939b20f/countries.geo.json"
    )
    fetch = re.search(r"\bfetch\(BORDERS_URL,\s*\{([^}]+)\}\)", js)
    assert fetch is not None
    assert re.search(
        r"\bintegrity:\s*'sha384-VZJe0puRWjMAECwbolx5rcjIZQVEyaJtuMLckjqxICjn/numWj1CYN48Iq04fB8c'",
        fetch[1],
    )
    assert re.search(r"\bmode:\s*'cors'", fetch[1])


class TestVenusColors:
    """Verify the theme colour palette is present in style.css."""

    def test_primary_blue(self):
        css = _read_static("style.css")
        assert "--ve-blue: #0284C7" in css

    def test_background(self):
        css = _read_static("style.css")
        assert "--ve-bg: #171717" in css

    def test_text_color(self):
        css = _read_static("style.css")
        assert "--ve-text: #FAFAF9" in css

    def test_text_dim(self):
        css = _read_static("style.css")
        assert "--ve-text-dim: #A8A29E" in css

    def test_surface_background(self):
        css = _read_static("style.css")
        assert "--ve-bg-surface: #292524" in css

    def test_widget_background(self):
        css = _read_static("style.css")
        assert "--ve-bg-widget: #11263B" in css

    def test_green(self):
        css = _read_static("style.css")
        assert "--ve-green: #65A30D" in css

    def test_orange(self):
        css = _read_static("style.css")
        assert "--ve-orange: #FB923C" in css

    def test_red(self):
        css = _read_static("style.css")
        assert "--ve-red: #F87171" in css


class TestHtmlReferences:
    """Verify index.html references external CSS and JS correctly."""

    def test_css_link(self):
        html = _read_static("index.html")
        assert 'href="/static/style.css"' in html

    def test_js_script(self):
        html = _read_static("index.html")
        # app.js was split into an ordered app-*.js bundle.
        assert 'src="/static/app-core.js"' in html
        assert 'src="/static/app-init.js"' in html


class TestNoInlineCode:
    """Verify no inline styles or scripts in index.html."""

    def test_no_inline_styles(self):
        html = _read_static("index.html")
        assert "<style>" not in html, "Found inline <style> tag in index.html"

    def test_no_inline_scripts(self):
        html = _read_static("index.html")
        # Find all <script tags -- each must have a src= attribute
        import re
        script_tags = re.findall(r"<script[^>]*>", html)
        for tag in script_tags:
            assert "src=" in tag, f"Found inline <script> without src: {tag}"


class TestSidebarNavigation:
    """Verify sidebar navigation structure for device-centric architecture."""

    def test_device_sidebar_container(self):
        html = _read_static("index.html")
        assert 'id="device-sidebar"' in html

    def test_add_device_button(self):
        """Add button is rendered inline in each Standort group header by JS."""
        js = _read_app_bundle()
        assert 've-sidebar-add-btn' in js
        assert 'showAddDeviceModal' in js
        # The click handler on the add button must open the add-device modal.
        assert re.search(
            r"querySelector\('\.ve-sidebar-add-btn'\)[\s\S]{0,300}?"
            r"addEventListener\('click'[\s\S]{0,200}?showAddDeviceModal\(",
            js,
        )

    def test_device_content_area(self):
        html = _read_static("index.html")
        assert 'id="device-content"' in html

    def test_sidebar_header(self):
        html = _read_static("index.html")
        assert "sidebar-header" in html


class TestResponsiveBreakpoints:
    """Verify responsive media queries exist."""

    def test_tablet_breakpoint(self):
        css = _read_static("style.css")
        assert "1024px" in css

    def test_mobile_breakpoint(self):
        css = _read_static("style.css")
        assert "768px" in css

    def test_has_media_queries(self):
        css = _read_static("style.css")
        assert "@media" in css


class TestLayoutClasses:
    """Verify key layout classes are defined in CSS."""

    def test_app_shell(self):
        css = _read_static("style.css")
        assert "app-shell" in css

    def test_ve_panel(self):
        css = _read_static("style.css")
        assert ".ve-panel" in css

    def test_ve_card(self):
        css = _read_static("style.css")
        assert ".ve-card" in css

    def test_ve_grid(self):
        css = _read_static("style.css")
        assert ".ve-grid" in css

    def test_ve_dot(self):
        css = _read_static("style.css")
        assert ".ve-dot" in css
