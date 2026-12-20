from playwright.sync_api import Page, expect


def test_heading(page: Page):
    page.goto("http://localhost:5173/")
    expect(page.get_by_role("heading", name="Make Family Memories in New Orleans!")).to_be_visible()


def test_add_button(page: Page):
    page.goto("http://localhost:5173/")
    expect(page.get_by_role("link", name="Add Activity")).to_be_visible()


def test_explore_activities_link(page: Page):
    page.goto("http://localhost:5173/")
    expect(page.get_by_role("link", name="Explore Activities")).to_be_visible()