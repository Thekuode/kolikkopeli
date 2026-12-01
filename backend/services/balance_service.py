from db.models import User


class BalanceService:
    """RTP ekan talletuksen ja pelikertojen mukaan.

    Symbolien painoja ei kirjoiteta tietokantaan. Pyöräytys lukee
    päätöksen täältä ja palauttaa valmiit rullat vastauksessa.
    """

    FIRST_DEPOSIT_WIN_SPINS = 3

    def __init__(self, user: User) -> None:
        self.user = user

    def guaranteed_win(self) -> bool:
        """Eka talletus: 3 ensimmäistä pyöräytystä aina jokin symboli."""
        return (
            self.user.deposit_count == 1
            and self.user.spin_count < self.FIRST_DEPOSIT_WIN_SPINS
        )

    def record_spin(self) -> None:
        if self.user.deposit_count >= 1:
            self.user.spin_count += 1
