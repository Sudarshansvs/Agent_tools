export interface Alarm {
  id: string;
  hour: number;
  minute: number;
  period: 'AM' | 'PM';
  label: string;
  days: string[];
  isActive: boolean;
  isAIMode: boolean;
  goal?: string;
  context?: string;
}

export type ViewState = 'HOME' | 'ADD_ALARM' | 'RINGING';

export const DAYS_OF_WEEK = ['M', 'T', 'W', 'T', 'F', 'S', 'S'];
