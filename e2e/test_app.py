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


def test_search_placeholder(page: Page):
    page.goto("http://localhost:5173/activities")
    expect(page.get_by_placeholder("search by activity or location")).to_be_visible()


def test_heading_from_recorder(page: Page):
    page.goto("http://localhost:5173/")
    expect(page.get_by_role("heading", name="Make Family Memories in New Orleans!")).to_be_visible()


def test_add_activity_requires_fields(page: Page):
    page.goto("http://localhost:5173/add-activity")
    add = page.get_by_role("button", name="Add Activity")
    expect(add).to_be_disabled()
    page.get_by_role("textbox").first.fill("Pie")
    expect(add).to_be_enabled()


def test_browser_tab_title(page: Page):
    page.goto("http://localhost:5173/")
    expect(page).to_have_title("Family Activities Planner")