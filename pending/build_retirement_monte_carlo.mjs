import fs from "node:fs/promises";
import path from "node:path";
import { SpreadsheetFile, Workbook } from "@oai/artifact-tool";

const root = "D:/Sharing/AI Agent/Antigravity/Obsidian/0618 投資簡報設計";
const outputPath = path.join(root, "raw_data", "02_模型與數據/退休金蒙特卡洛/老王退休金蒙特卡洛模擬_修正版_no_name_fix.xlsx");
const normalApprox =
  "((RAND()+RAND()+RAND()+RAND()+RAND()+RAND()+RAND()+RAND()+RAND()+RAND()+RAND()+RAND())-6)";

const workbook = Workbook.create();
const cover = workbook.worksheets.add("使用說明");
const assumptions = workbook.worksheets.add("Assumptions");
const sim = workbook.worksheets.add("Simulation");
const summary = workbook.worksheets.add("Summary");
const checks = workbook.worksheets.add("Checks");

for (const sheet of [cover, assumptions, sim, summary, checks]) {
  sheet.showGridLines = false;
}

function styleTitle(range) {
  range.format = {
    fill: "#1F2937",
    font: { color: "#FFFFFF", bold: true, size: 16 },
    horizontalAlignment: "left",
  };
}

function styleHeader(range) {
  range.format = {
    fill: "#374151",
    font: { color: "#FFFFFF", bold: true },
    horizontalAlignment: "center",
    verticalAlignment: "center",
  };
}

function styleSubHeader(range) {
  range.format = {
    fill: "#E8DDCF",
    font: { bold: true, color: "#1F2937" },
  };
}

function setWidths(sheet, widths) {
  widths.forEach((width, index) => {
    sheet.getRangeByIndexes(0, index, 1, 1).format.columnWidthPx = width;
  });
}

function colLetter(indexOneBased) {
  let n = indexOneBased;
  let letters = "";
  while (n > 0) {
    const rem = (n - 1) % 26;
    letters = String.fromCharCode(65 + rem) + letters;
    n = Math.floor((n - 1) / 26);
  }
  return letters;
}

cover.getRange("A1:F1").merge();
cover.getRange("A1").values = [["老王退休金蒙特卡洛模擬 - 修正版"]];
styleTitle(cover.getRange("A1:F1"));
cover.getRange("A3:F3").merge();
cover.getRange("A3").values = [["用途"]];
styleSubHeader(cover.getRange("A3:F3"));
cover.getRange("A4:F7").values = [
  ["本 workbook 用於教學展示：退休金不是單一路徑，而是許多可能人生的分布。", null, null, null, null, null],
  ["請先在 Assumptions 修改藍色輸入格，再回到 Summary 查看成功率、分位數與圖表。", null, null, null, null, null],
  ["Simulation 工作表保留 1000 次年度路徑，公式使用 12 個 RAND() 加總近似常態分布，按 F9 可重新抽樣。", null, null, null, null, null],
  ["此表依使用者提供之影片構想整理，保留可教學、可修改、可稽核的 Excel 結構。", null, null, null, null, null],
];
cover.getRange("A4:F7").merge(true);
cover.getRange("A9:F9").merge();
cover.getRange("A9").values = [["Workbook Map"]];
styleSubHeader(cover.getRange("A9:F9"));
cover.getRange("A10:C15").values = [
  ["Sheet", "Role", "How to use"],
  ["Assumptions", "輸入參數", "改年齡、提撥、支出、報酬、波動與模擬次數"],
  ["Simulation", "1000 條路徑", "每列是一種可能人生，按 F9 重新抽樣"],
  ["Summary", "摘要與圖表", "看成功率、分位數、失敗數與代表路徑"],
  ["Checks", "模型檢查", "確認年齡、模擬次數、公式範圍與錯誤狀態"],
  ["使用說明", "教學入口", "上台或交接時先看這頁"],
];
styleHeader(cover.getRange("A10:C10"));
cover.getRange("A10:C15").format.borders = { insideHorizontal: { style: "Continuous", color: "#D1D5DB" } };
setWidths(cover, [160, 180, 520, 120, 120, 120]);
cover.getRange("A4:F15").format.wrapText = true;

assumptions.getRange("A1:D1").merge();
assumptions.getRange("A1").values = [["Assumptions - 可調整輸入"]];
styleTitle(assumptions.getRange("A1:D1"));
assumptions.getRange("A3:D3").values = [["Item", "Value", "Unit", "Notes"]];
styleHeader(assumptions.getRange("A3:D3"));
assumptions.getRange("A4:D16").values = [
  ["Current Age", 30, "years", "目前年齡"],
  ["Retirement Age", 60, "years", "開始提領年齡"],
  ["Target Age", 85, "years", "模擬到幾歲"],
  ["Initial Assets", 100000, "TWD", "目前可投資資產"],
  ["Annual Savings Before Retirement", 15000, "TWD/year", "退休前每年投入"],
  ["Annual Spending at Retirement", 50000, "TWD/year", "退休第一年生活費，後續隨通膨調整"],
  ["Inflation Rate", 0.025, "%", "支出年增率"],
  ["Expected Nominal Return", 0.07, "%", "投資組合年化名目報酬"],
  ["Portfolio Volatility", 0.12, "%", "投資組合年化標準差"],
  ["Number of Trials", 1000, "count", "目前固定輸出 1000 條路徑"],
  ["Success Threshold", 0, "TWD", "Target Age 資產大於此值視為成功"],
  ["Source Model", "YouTube + Gemini draft repaired", "text", "原始檔：02_模型與數據/退休金蒙特卡洛/老王退休金蒙特卡洛模擬.xlsx"],
  ["Recalculate", "Press F9 in Excel", "instruction", "RAND() 會重新抽樣；為避免部分 Excel 對 NORM.INV 顯示名稱錯誤，本表採 12 個 RAND() 加總近似常態"],
];
assumptions.getRange("B4:B14").format = { font: { color: "#0000FF" }, fill: "#FFF2CC" };
assumptions.getRange("B10:B12").format.numberFormat = "0.0%";
assumptions.getRange("B7:B9").format.numberFormat = "$#,##0";
assumptions.getRange("B4:B6").format.numberFormat = "0";
assumptions.getRange("A3:D16").format.borders = { insideHorizontal: { style: "Continuous", color: "#D1D5DB" } };
assumptions.getRange("A3:D16").format.wrapText = true;
setWidths(assumptions, [260, 150, 130, 420]);

const startAge = 30;
const targetAge = 85;
const ages = Array.from({ length: targetAge - startAge + 1 }, (_, i) => startAge + i);
const ageStartCol = 5; // F column
const trialStartRow = 6;
const trialCount = 1000;
const ageEndCol = ageStartCol + ages.length - 1;
const ageEndLetter = "BI";

sim.getRange("A1:BI1").merge();
sim.getRange("A1").values = [["Simulation - 1000 Monte Carlo Paths"]];
styleTitle(sim.getRange("A1:BI1"));
sim.getRange("A3:E3").values = [["Trial", "Final Balance", "Minimum Balance", "Failure Age", "Status"]];
styleHeader(sim.getRange("A3:E3"));
sim.getRangeByIndexes(2, ageStartCol, 1, ages.length).values = [ages];
styleHeader(sim.getRangeByIndexes(2, ageStartCol, 1, ages.length));

const rows = [];
for (let r = 0; r < trialCount; r += 1) {
  rows.push([r + 1, null, null, null, null]);
}
sim.getRangeByIndexes(trialStartRow - 1, 0, trialCount, 5).values = rows;

for (let row = trialStartRow; row < trialStartRow + trialCount; row += 1) {
  sim.getRange(`B${row}`).formulas = [[`=INDEX(F${row}:${ageEndLetter}${row},1,Assumptions!$B$6-Assumptions!$B$4+1)`]];
  sim.getRange(`C${row}`).formulas = [[`=MIN(F${row}:${ageEndLetter}${row})`]];
  sim.getRange(`D${row}`).formulas = [[`=IF(C${row}>Assumptions!$B$14,"No failure",INDEX($F$3:$${ageEndLetter}$3,1,MATCH(Assumptions!$B$14,F${row}:${ageEndLetter}${row},0)))`]];
  sim.getRange(`E${row}`).formulas = [[`=IF(B${row}>Assumptions!$B$14,"Success","Failure")`]];
  sim.getRange(`F${row}`).formulas = [["=Assumptions!$B$7"]];
  for (let c = 1; c < ages.length; c += 1) {
    const col = colLetter(ageStartCol + c + 1);
    const prevCol = colLetter(ageStartCol + c);
    const ageCell = `${col}$3`;
    sim.getRange(`${col}${row}`).formulas = [[
      `=MAX(0,IF(${ageCell}<Assumptions!$B$5,(${prevCol}${row}+Assumptions!$B$8)*(1+Assumptions!$B$11+Assumptions!$B$12*${normalApprox}),(${prevCol}${row}-Assumptions!$B$9*(1+Assumptions!$B$10)^(${ageCell}-Assumptions!$B$5))*(1+Assumptions!$B$11+Assumptions!$B$12*${normalApprox})))`,
    ]];
  }
}

sim.getRange(`B${trialStartRow}:${ageEndLetter}${trialStartRow + trialCount - 1}`).format.numberFormat = "$#,##0;[Red]($#,##0);-";
sim.getRange(`A3:${ageEndLetter}${trialStartRow + trialCount - 1}`).format.borders = { insideHorizontal: { style: "Continuous", color: "#E5E7EB" } };
sim.freezePanes.freezeRows(3);
sim.freezePanes.freezeColumns(5);
setWidths(sim, [60, 130, 130, 115, 90, ...Array(ages.length).fill(95)]);

summary.getRange("A1:L1").merge();
summary.getRange("A1").values = [["Summary - Retirement Monte Carlo Dashboard"]];
styleTitle(summary.getRange("A1:L1"));
summary.getRange("A3:B11").values = [
  ["Metric", "Value"],
  ["Success Rate", null],
  ["Failure Rate", null],
  ["Median Final Balance", null],
  ["10th Percentile Final Balance", null],
  ["90th Percentile Final Balance", null],
  ["Average Final Balance", null],
  ["Worst Final Balance", null],
  ["Best Final Balance", null],
];
styleHeader(summary.getRange("A3:B3"));
summary.getRange("B4:B11").formulas = [
  [`=COUNTIF(Simulation!$E$${trialStartRow}:$E$${trialStartRow + trialCount - 1},"Success")/Assumptions!$B$13`],
  [`=1-B4`],
  [`=MEDIAN(Simulation!$B$${trialStartRow}:$B$${trialStartRow + trialCount - 1})`],
  [`=PERCENTILE.INC(Simulation!$B$${trialStartRow}:$B$${trialStartRow + trialCount - 1},0.1)`],
  [`=PERCENTILE.INC(Simulation!$B$${trialStartRow}:$B$${trialStartRow + trialCount - 1},0.9)`],
  [`=AVERAGE(Simulation!$B$${trialStartRow}:$B$${trialStartRow + trialCount - 1})`],
  [`=MIN(Simulation!$B$${trialStartRow}:$B$${trialStartRow + trialCount - 1})`],
  [`=MAX(Simulation!$B$${trialStartRow}:$B$${trialStartRow + trialCount - 1})`],
];
summary.getRange("B4:B5").format.numberFormat = "0.0%";
summary.getRange("B6:B11").format.numberFormat = "$#,##0;[Red]($#,##0);-";
summary.getRange("N3:S3").values = [["Age", "Trial 1", "Trial 2", "Trial 3", "Trial 4", "Trial 5"]];
styleHeader(summary.getRange("N3:S3"));
for (let i = 0; i < ages.length; i += 1) {
  const row = 4 + i;
  const simCol = colLetter(ageStartCol + i + 1);
  summary.getRange(`N${row}`).formulas = [[`=Simulation!${simCol}$3`]];
  for (let t = 0; t < 5; t += 1) {
    const col = colLetter(15 + t);
    summary.getRange(`${col}${row}`).formulas = [[`=Simulation!${simCol}${trialStartRow + t}`]];
  }
}
summary.getRange(`O4:S${4 + ages.length - 1}`).format.numberFormat = "$#,##0";
const chart = summary.charts.add("line", summary.getRange(`N3:S${4 + ages.length - 1}`));
chart.title = "Representative Monte Carlo Retirement Paths";
chart.hasLegend = true;
chart.xAxis = { axisType: "textAxis" };
chart.yAxis = { numberFormatCode: "$#,##0" };
chart.setPosition("D3", "L24");
summary.getRange("A3:B11").format.borders = { insideHorizontal: { style: "Continuous", color: "#D1D5DB" } };
setWidths(summary, [230, 150, 30, 90, 120, 120, 120, 120, 120, 90, 90, 90, 12, 70, 115, 115, 115, 115, 115]);

checks.getRange("A1:F1").merge();
checks.getRange("A1").values = [["Checks - Model Integrity"]];
styleTitle(checks.getRange("A1:F1"));
checks.getRange("A3:F3").values = [["Check", "Actual", "Expected", "Difference", "Status", "Notes"]];
styleHeader(checks.getRange("A3:F3"));
checks.getRange("A4:F10").values = [
  ["Current age < retirement age", null, true, null, null, "Assumptions!B4 < B5"],
  ["Retirement age <= target age", null, true, null, null, "Assumptions!B5 <= B6"],
  ["Trial count", null, 1000, null, null, "Simulation rows"],
  ["Success + failure = 100%", null, 1, null, null, "Summary B4 + B5"],
  ["No negative balances", null, true, null, null, "MAX(0, ...) should prevent negative balances"],
  ["Target age within model range", null, true, null, null, "Uses fixed age columns 30-85"],
  ["Overall model status", null, "OK", null, null, "Aggregates checks above"],
];
checks.getRange("B4:B10").formulas = [
  ["=Assumptions!B4<Assumptions!B5"],
  ["=Assumptions!B5<=Assumptions!B6"],
  [`=COUNTA(Simulation!A${trialStartRow}:A${trialStartRow + trialCount - 1})`],
  ["=Summary!B4+Summary!B5"],
  [`=MIN(Simulation!F${trialStartRow}:${ageEndLetter}${trialStartRow + trialCount - 1})>=0`],
  ["=AND(Assumptions!B4=30,Assumptions!B6=85)"],
  ['=IF(COUNTIF(E4:E9,"OK")=6,"OK","REVIEW")'],
];
checks.getRange("D4:D10").formulas = [
  ["=IF(B4=C4,0,1)"],
  ["=IF(B5=C5,0,1)"],
  ["=B6-C6"],
  ["=B7-C7"],
  ["=IF(B8=C8,0,1)"],
  ["=IF(B9=C9,0,1)"],
  ['=IF(B10=C10,0,1)'],
];
checks.getRange("E4:E10").formulas = [
  ['=IF(D4=0,"OK","REVIEW")'],
  ['=IF(D5=0,"OK","REVIEW")'],
  ['=IF(D6=0,"OK","REVIEW")'],
  ['=IF(ABS(D7)<0.000001,"OK","REVIEW")'],
  ['=IF(D8=0,"OK","REVIEW")'],
  ['=IF(D9=0,"OK","REVIEW")'],
  ['=B10'],
];
checks.getRange("A3:F10").format.borders = { insideHorizontal: { style: "Continuous", color: "#D1D5DB" } };
setWidths(checks, [260, 130, 130, 110, 100, 360]);

const output = await SpreadsheetFile.exportXlsx(workbook);
await output.save(outputPath);
console.log(outputPath);
