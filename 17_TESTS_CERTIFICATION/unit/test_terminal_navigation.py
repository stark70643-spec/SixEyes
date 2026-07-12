from app.services.terminal_navigation import Page, visible_pages


def test_visibility_requires_permission_and_capability():
    pages=[Page('signals','/signals',frozenset({'VIEW'}),frozenset({'SIGNALS'})),Page('admin','/admin',frozenset({'ADMIN'}),frozenset())]
    result=visible_pages(pages=pages,user_permissions={'VIEW'},available_capabilities={'SIGNALS'})
    assert result==['signals']


def test_missing_capability_hides_page():
    pages=[Page('news','/news',frozenset(),frozenset({'NEWS'}))]
    assert visible_pages(pages=pages,user_permissions=set(),available_capabilities=set())==[]
