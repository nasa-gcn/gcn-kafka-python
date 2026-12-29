import certifi

from gcn_kafka import core


def test_get_config_consumer(monkeypatch):
    monkeypatch.setattr(core, "uuid4", lambda: "group_id")
    default_cert_location = certifi.where()
    assert core.get_config(
        "consumer",
        {"hello": "world"},
        client_id="client_id",
        client_secret="client_secret",
    ) == {
        "bootstrap.servers": "kafka.gcn.nasa.gov",
        "group.id": "group_id",
        "hello": "world",
        "https.ca.location": default_cert_location,
        "sasl.mechanisms": "OAUTHBEARER",
        "sasl.oauthbearer.client.id": "client_id",
        "sasl.oauthbearer.client.secret": "client_secret",
        "sasl.oauthbearer.method": "oidc",
        "sasl.oauthbearer.token.endpoint.url": "https://auth.gcn.nasa.gov/oauth2/token",
        "security.protocol": "sasl_ssl",
        "ssl.ca.location": default_cert_location,
    }


def test_get_config_producer():
    default_cert_location = certifi.where()
    assert core.get_config(
        "producer",
        {"hello": "world"},
        client_id="client_id",
        client_secret="client_secret",
    ) == {
        "bootstrap.servers": "kafka.gcn.nasa.gov",
        "compression.type": "zstd",
        "hello": "world",
        "https.ca.location": default_cert_location,
        "sasl.mechanisms": "OAUTHBEARER",
        "sasl.oauthbearer.client.id": "client_id",
        "sasl.oauthbearer.client.secret": "client_secret",
        "sasl.oauthbearer.method": "oidc",
        "sasl.oauthbearer.token.endpoint.url": "https://auth.gcn.nasa.gov/oauth2/token",
        "security.protocol": "sasl_ssl",
        "ssl.ca.location": default_cert_location,
    }


def test_update_config_no_overwrite():
    config = {
        "client_id": "qwertyuiopasdfghjklzxcvbnm",
        "client_secret": "qwertyuiopljhgfdsazxcvbnmlkjhgfdsaertyuio",
        "domain": "test.test.test",
    }

    newConfig = core.update_config(config, client_id=None, client_secret=None)

    assert newConfig == config


def test_update_config_with_overwrite():
    config = {
        "client_id": "qwertyuiopasdfghjklzxcvbnm",
        "client_secret": "qwertyuiopljhgfdsazxcvbnmlkjhgfdsaertyuio",
        "domain": "test.test.test",
    }

    newConfig = core.update_config(
        config,
        client_id="client_id update Success",
        client_secret="client_secret update Success",
    )

    assert newConfig["client_id"] == "client_id update Success"
    assert newConfig["client_secret"] == "client_secret update Success"
