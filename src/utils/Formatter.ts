export class DateFormatter {
  static parseDisplayDate(value: string): Date | null {
    const match = /^(\d{2})\/(\d{2})\/(\d{4})$/.exec(value.trim());
    return match ? DateFormatter.createValidDate(match) : null;
  }

  static parseDatabaseDateTime(value: string): Date | null {
    const match = /^(\d{2})-(\d{2})-(\d{4}) (\d{2}):(\d{2})$/.exec(value.trim());
    return match ? DateFormatter.createValidDate(match, true) : null;
  }

  static parseDateTimeLocal(value: string): Date | null {
    const match = /^(\d{4})-(\d{2})-(\d{2})T(\d{2}):(\d{2})$/.exec(value.trim());
    if (!match) {
      return null;
    }
    return DateFormatter.createValidDateFromParts(
      Number(match[3]),
      Number(match[2]),
      Number(match[1]),
      Number(match[4]),
      Number(match[5])
    );
  }

  static displayDateTimeLocal(date: Date): string {
    const datePart = [
      date.getFullYear(),
      String(date.getMonth() + 1).padStart(2, "0"),
      String(date.getDate()).padStart(2, "0")
    ].join("-");
    const timePart = [
      String(date.getHours()).padStart(2, "0"),
      String(date.getMinutes()).padStart(2, "0")
    ].join(":");
    return `${datePart}T${timePart}`;
  }

  private static createValidDate(match: RegExpExecArray, includesTime = false): Date | null {
    const day = Number(match[1]);
    const month = Number(match[2]) - 1;
    const year = Number(match[3]);
    const hour = includesTime ? Number(match[4]) : 0;
    const minute = includesTime ? Number(match[5]) : 0;
    const date = new Date(year, month, day, hour, minute, 0, 0);
    const valid = date.getFullYear() === year &&
      date.getMonth() === month &&
      date.getDate() === day &&
      date.getHours() === hour &&
      date.getMinutes() === minute;
    return valid ? date : null;
  }

  private static createValidDateFromParts(
    day: number,
    monthNumber: number,
    year: number,
    hour: number,
    minute: number
  ): Date | null {
    const month = monthNumber - 1;
    const date = new Date(year, month, day, hour, minute, 0, 0);
    const valid = date.getFullYear() === year &&
      date.getMonth() === month &&
      date.getDate() === day &&
      date.getHours() === hour &&
      date.getMinutes() === minute;
    return valid ? date : null;
  }

  static endOfDay(date: Date): Date {
    return new Date(date.getFullYear(), date.getMonth(), date.getDate(), 23, 59, 59, 999);
  }

  static isWithin(date: Date, startDate: Date, endDate: Date): boolean {
    return date >= startDate && date <= DateFormatter.endOfDay(endDate);
  }

  static displayDateTime(date: Date): string {
    const datePart = [
      String(date.getDate()).padStart(2, "0"),
      String(date.getMonth() + 1).padStart(2, "0"),
      date.getFullYear()
    ].join("-");
    const timePart = [
      String(date.getHours()).padStart(2, "0"),
      String(date.getMinutes()).padStart(2, "0")
    ].join(":");
    return `${datePart} ${timePart}`;
  }
}

export class TextFormatter {
  static currency(value: number): string {
    return new Intl.NumberFormat("en-US").format(value);
  }

  static escape(value: string | number | null | undefined): string {
    return String(value ?? "")
      .replaceAll("&", "&amp;")
      .replaceAll("<", "&lt;")
      .replaceAll(">", "&gt;")
      .replaceAll('"', "&quot;")
      .replaceAll("'", "&#39;");
  }
}
