using System;
using System.Diagnostics;
using System.IO;
using System.Linq;
using System.Windows.Forms;

static class Launcher {
    static string Quote(string a) {
        return "\"" + a.Replace("\"", "\\\"") + (a.EndsWith("\\") ? "\\" : "") + "\"";
    }
    [STAThread] static int Main(string[] args) {
        try {
            string root = AppDomain.CurrentDomain.BaseDirectory;
            var all = new[] { "-B", "-E", "-s", Path.Combine(root, "main.py") }.Concat(args);
            var start = new ProcessStartInfo(Path.Combine(root, @"python\pythonw.exe"), String.Join(" ", all.Select(Quote)));
            start.UseShellExecute = false;
            start.WorkingDirectory = root;
            using (var p = Process.Start(start)) { p.WaitForExit(); return p.ExitCode; }
        } catch (Exception ex) {
            MessageBox.Show(ex.Message, "Omid Fetch System");
            return 1;
        }
    }
}
