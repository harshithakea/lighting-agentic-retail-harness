def test_lumenos_package_imports():
    import lumenos

    assert lumenos is not None


def test_project_has_expected_version():
    from importlib.metadata import version

    assert version("lumenos") == "0.1.0"
