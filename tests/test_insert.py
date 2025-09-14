import pytest

from src.article import Article


@pytest.fixture
def one_article() -> Article:
    Article.articles = dict()
    return Article.insert("test", "test")


@pytest.fixture
def two_articles() -> Article:
    Article.articles = dict()
    Article.insert("test", "test")
    return Article.insert("test", "test")


def test_insert(one_article: Article) -> None:
    """
    Тест для проверки, что количество статей равно единице
    """
    assert len(Article.articles) == 1


def test_article_id(one_article: Article) -> None:
    """
    Тест на проверку установки ID статьи
    """
    assert one_article.article_id == 1


def test_increase_id(two_articles: Article) -> None:
    """
    Тест на проверку увеличения ID статьи
    """
    assert two_articles.article_id == 2


def test_increase_articles_count(two_articles: Article) -> None:
    """
    Тест на увеличение списка статей
    """
    assert len(Article.articles) == 2
