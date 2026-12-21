<script>
import {
  Chart,
  LineController,
  LineElement,
  PointElement,
  LinearScale,
  CategoryScale,
  Title,
  Tooltip,
  Legend
} from 'chart.js';

Chart.register(
    LineController,
    LineElement,
    PointElement,
    LinearScale,
    CategoryScale,
    Title,
    Tooltip,
    Legend
);
const LineChart = {
  props: {
    datasets: {
      type: Array,
    },
    show_ob: Boolean,
    pen_range: Number,
    ta: Number,
    show_ob_fixed_r: Boolean,
  },

  data() {
    return {
      chart: null,
    };
  },

  mounted() {
    this.chart = new Chart(this.$refs.chartCanvas, {
      type: "line",
      data: { datasets: this.datasets },
      options: {
        responsive: true,
        maintainAspectRatio: false,
        animation: false,
        scales: {
          x: {
            type: "linear",
            ticks: { precision: 0, stepSize:  500 },
            title: { display: true, text: "Range (yards)" },
            grid: { color: "#334155" },
          },
          pen: {
            ticks: { precision: 0},
            title: { display: true, text: "Penetration (inches)" },
            grid: { color: "#334155" },
            axis: 'y',
          },
          vs: {
            type: 'linear',
            ticks: { precision: 0, stepSize: this.show_ob ? 5 : 100 },
            title: { display: true, text: this.show_ob ? "Impact Angle" : "Striking Velocity (ft/s)" },
            position: 'right',
            grid: {
              drawOnChartArea: false,
            },
          },
        }
      },
      plugins: [
        {
          id: 'horizontalLine',
          afterDraw(chart) {
            if (this.show_ob_fixed_r){
              return
            }
            const { ctx, chartArea, scales } = chart;
            const y = scales.pen.getPixelForValue(this.ta);
            ctx.save();
            ctx.beginPath();
            ctx.moveTo(chartArea.left, y);
            ctx.lineTo(chartArea.right, y);
            ctx.strokeStyle = '#7f90a9';
            ctx.lineWidth = 1;
            ctx.stroke();
            ctx.restore();
            const x = scales.x.getPixelForValue(this.pen_range);
            ctx.save();
            ctx.beginPath();
            ctx.moveTo(x, chartArea.top);
            ctx.lineTo(x, chartArea.bottom);
            ctx.strokeStyle = '#7f90a9';
            ctx.lineWidth = 1;
            ctx.stroke();
            ctx.restore();
          }
        }
      ]

    });
  },

  beforeUnmount() {
    this.chart?.destroy();
  },
  methods: {
    async redrawChart() {
      this.chart?.destroy();

      this.chart = new Chart(this.$refs.chartCanvas, {
        type: "line",
        data: { datasets: this.datasets },
        options: {
          responsive: true,
          maintainAspectRatio: false,
          animation: false,
          scales: {
            x: {
              type: "linear",
              ticks: { precision: 0, stepSize:  500 },
              title: { display: true, text: "Range (yards)" },
              grid: { color: "#334155" },
            },
            pen: {
              ticks: { precision: 0},
              title: { display: true, text: "Penetration (inches)" },
              grid: { color: "#334155" },
              axis: 'y',
            },
            vs: {
              type: 'linear',
              ticks: { precision: 0, stepSize: this.show_ob ? 5 : 100 },
              title: { display: true, text: this.show_ob ? "Impact Angle" : "Striking Velocity (ft/s)" },
              position: 'right',
              grid: {
                drawOnChartArea: false,
              },
            },
          }
        },
        plugins: [
          {
            id: 'horizontalLine',
            afterDraw(chart) {
              if (this.show_ob_fixed_r){
                return
              }
              const { ctx, chartArea, scales } = chart;
              const y = scales.pen.getPixelForValue(this.ta);
              ctx.save();
              ctx.beginPath();
              ctx.moveTo(chartArea.left, y);
              ctx.lineTo(chartArea.right, y);
              ctx.strokeStyle = '#7f90a9';
              ctx.lineWidth = 1;
              ctx.stroke();
              ctx.restore();
              const x = scales.x.getPixelForValue(this.pen_range);
              ctx.save();
              ctx.beginPath();
              ctx.moveTo(x, chartArea.top);
              ctx.lineTo(x, chartArea.bottom);
              ctx.strokeStyle = '#7f90a9';
              ctx.lineWidth = 1;
              ctx.stroke();
              ctx.restore();
            }
          }
        ]
      });
    }
  },


};

export default LineChart;

</script>

<template>
  <canvas ref="chartCanvas"></canvas>
</template>

<style scoped>

</style>
