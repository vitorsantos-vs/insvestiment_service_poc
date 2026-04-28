import { Component } from '@angular/core';
import { GridProventosComponent } from './components/grid-proventos/grid-proventos';
@Component({
  selector: 'app-root',
  standalone: true,
  imports: [GridProventosComponent],
  templateUrl: './app.html',
  styleUrls: ['./app.css']
})
export class AppComponent {
  title = 'frontend-angular';
}