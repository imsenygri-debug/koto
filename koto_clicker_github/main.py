from pathlib import Path
import json

from kivy.app import App
from kivy.core.window import Window
from kivy.metrics import dp
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.floatlayout import FloatLayout
from kivy.uix.image import Image
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.widget import Widget
from kivy.graphics import Color, RoundedRectangle


class CatClicker(App):
    def build(self):
        self.title = "Кото-кликер"
        self.score = 0
        self.clicks = 0
        self.save_path = Path(self.user_data_dir) / "save.json"
        self.load_game()

        # На компьютере окно будет удобного размера; на телефоне интерфейс
        # автоматически подстроится под доступную ширину и высоту.
        Window.minimum_width = 320
        Window.minimum_height = 480
        Window.clearcolor = (0.12, 0.10, 0.16, 1)

        root = BoxLayout(orientation="vertical", padding=dp(16), spacing=dp(10))

        title = Label(
            text="[b]КОТО-КЛИКЕР[/b]",
            markup=True, font_size="28sp",
            color=(1, 0.86, 0.62, 1), size_hint_y=None, height=dp(48)
        )
        root.add_widget(title)

        self.score_label = Label(
            text="", markup=True, font_size="25sp",
            color=(1, 1, 1, 1), size_hint_y=None, height=dp(54)
        )
        root.add_widget(self.score_label)

        self.hint_label = Label(
            text="Нажимай на котика — получай очки!",
            font_size="15sp", color=(0.82, 0.79, 0.88, 1),
            size_hint_y=None, height=dp(30)
        )
        root.add_widget(self.hint_label)

        # Область с фотографией и прозрачной кнопкой поверх неё.
        cat_area = FloatLayout()
        with cat_area.canvas.before:
            Color(0.20, 0.17, 0.25, 1)
            self.cat_bg = RoundedRectangle(radius=[dp(22)])
        cat_area.bind(pos=self._update_bg, size=self._update_bg)

        photo = Image(
            source=str(Path(__file__).parent / "assets" / "cat.webp"),
            allow_stretch=True, keep_ratio=True,
            size_hint=(1, 1), pos_hint={"x": 0, "y": 0}
        )
        cat_area.add_widget(photo)

        tap = Button(
            text="", background_normal="", background_down="",
            background_color=(1, 1, 1, 0),
            size_hint=(1, 1), pos_hint={"x": 0, "y": 0}
        )
        tap.bind(on_release=self.add_point)
        cat_area.add_widget(tap)
        root.add_widget(cat_area)

        self.click_label = Label(
            text="", font_size="16sp", color=(0.90, 0.87, 0.94, 1),
            size_hint_y=None, height=dp(32)
        )
        root.add_widget(self.click_label)

        reset = Button(
            text="Начать заново", size_hint=(1, None), height=dp(48),
            font_size="16sp", background_normal="",
            background_color=(0.55, 0.31, 0.70, 1),
            color=(1, 1, 1, 1)
        )
        reset.bind(on_release=self.reset_game)
        root.add_widget(reset)

        self.refresh_labels()
        return root

    def _update_bg(self, widget, *_):
        self.cat_bg.pos = widget.pos
        self.cat_bg.size = widget.size

    def add_point(self, *_):
        self.score += 1
        self.clicks += 1
        self.refresh_labels()
        self.save_game()

    def reset_game(self, *_):
        self.score = 0
        self.clicks = 0
        self.refresh_labels()
        self.save_game()

    def refresh_labels(self):
        self.score_label.text = f"[b]{self.score}[/b] очков ⭐"
        self.click_label.text = f"Нажатий: {self.clicks}"

    def load_game(self):
        try:
            data = json.loads(self.save_path.read_text(encoding="utf-8"))
            self.score = max(0, int(data.get("score", 0)))
            self.clicks = max(0, int(data.get("clicks", 0)))
        except (OSError, ValueError, TypeError):
            self.score = 0
            self.clicks = 0

    def save_game(self):
        try:
            self.save_path.parent.mkdir(parents=True, exist_ok=True)
            self.save_path.write_text(
                json.dumps({"score": self.score, "clicks": self.clicks}),
                encoding="utf-8"
            )
        except OSError:
            pass


if __name__ == "__main__":
    CatClicker().run()
