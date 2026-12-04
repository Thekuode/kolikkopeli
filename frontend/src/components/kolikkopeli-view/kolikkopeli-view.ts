import { Component, inject, OnInit, signal } from '@angular/core';
import { HttpClient, HttpErrorResponse } from '@angular/common/http';
import { firstValueFrom, timeout, TimeoutError } from 'rxjs';

export interface RollResult {
  user: string;
  bet: number;
  reels: string[];
  payout: number;
  net: number;
  win: boolean;
  balance: number;
}

interface BalanceResponse {
  user: string;
  balance: number;
}

@Component({
  selector: 'app-kolikkopeli-view',
  templateUrl: './kolikkopeli-view.html',
  styleUrl: './kolikkopeli-view.css',
})
export class KolikkopeliView implements OnInit {
  private readonly http = inject(HttpClient);
  private readonly apiBase = 'http://localhost:8000/api';
  private readonly requestTimeoutMs = 8000;

  readonly result = signal<RollResult | null>(null);
  readonly reels = signal<string[]>(['—', '—', '—']);
  readonly balance = signal<number | null>(null);
  readonly depositAmount = signal('');
  readonly error = signal<string | null>(null);
  readonly loading = signal(false);
  readonly depositing = signal(false);

  ngOnInit(): void {
    void this.loadBalance();
  }

  onDepositInput(event: Event): void {
    const value = (event.target as HTMLInputElement).value;
    this.depositAmount.set(value);
  }

  async loadBalance(): Promise<void> {
    try {
      const data = await firstValueFrom(
        this.http
          .get<BalanceResponse>(`${this.apiBase}/balance`)
          .pipe(timeout(this.requestTimeoutMs)),
      );
      this.balance.set(data.balance);
    } catch (err) {
      this.balance.set(null);
      if (this.isUnreachable(err)) {
        this.error.set('Yhteyttä ei saatu');
      }
    }
  }

  async deposit(): Promise<void> {
    const amount = Number.parseFloat(this.depositAmount());
    if (!Number.isFinite(amount) || amount <= 0) {
      this.error.set('Syötä positiivinen luku');
      return;
    }

    this.depositing.set(true);
    this.error.set(null);

    try {
      const data = await firstValueFrom(
        this.http
          .post<BalanceResponse>(`${this.apiBase}/deposit`, { amount })
          .pipe(timeout(this.requestTimeoutMs)),
      );
      this.balance.set(data.balance);
      this.depositAmount.set('');
    } catch (err) {
      this.error.set(this.messageFrom(err, 'Talletus epäonnistui'));
    } finally {
      this.depositing.set(false);
    }
  }

  async spin(): Promise<void> {
    this.loading.set(true);
    this.error.set(null);

    try {
      const data = await firstValueFrom(
        this.http
          .get<RollResult>(`${this.apiBase}/roll`)
          .pipe(timeout(this.requestTimeoutMs)),
      );
      this.result.set(data);
      this.reels.set(data.reels);
      this.balance.set(data.balance);
    } catch (err) {
      this.error.set(this.messageFrom(err, 'Pyöräytys epäonnistui'));
    } finally {
      this.loading.set(false);
    }
  }

  private messageFrom(err: unknown, fallback: string): string {
    if (this.isUnreachable(err)) {
      return 'Yhteyttä ei saatu';
    }
    const httpErr = err as HttpErrorResponse;
    return typeof httpErr.error?.detail === 'string'
      ? httpErr.error.detail
      : fallback;
  }

  private isUnreachable(err: unknown): boolean {
    return (
      err instanceof TimeoutError ||
      (err instanceof HttpErrorResponse &&
        (err.status === 0 || err.status === 503))
    );
  }
}
